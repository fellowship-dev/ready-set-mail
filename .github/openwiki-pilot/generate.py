"""Generate a public source map via OpenWiki's host-driven MCP lifecycle."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from handbook import exercise_cutover

root, output = map(Path, sys.argv[1:])
fixture = Path(__file__).parent
pages = json.loads((fixture / "pages.json").read_text())
by_path = {page["plan"]["path"]: page for page in pages}

with subprocess.Popen(
    ["openwiki", "mcp", "--host", "codex"],
    cwd=root,
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True,
    env=os.environ.copy(),
) as server:
    request_id = 0

    def notify(method):
        server.stdin.write(json.dumps({"jsonrpc": "2.0", "method": method}) + "\n")
        server.stdin.flush()

    def call(method, params):
        global request_id
        request_id += 1
        request = {"jsonrpc": "2.0", "id": request_id, "method": method, "params": params}
        server.stdin.write(json.dumps(request) + "\n")
        server.stdin.flush()
        for line in server.stdout:
            reply = json.loads(line)
            if reply.get("id") == request_id:
                if "error" in reply:
                    raise RuntimeError(reply["error"])
                return reply["result"]
        raise RuntimeError(f"OpenWiki exited during {method}")

    def tool(name, **arguments):
        result = call("tools/call", {"name": f"openwiki_{name}", "arguments": arguments})
        if result.get("isError") or "structuredContent" not in result:
            raise RuntimeError(result)
        data = result["structuredContent"]
        print(f"{name}: {data.get('status', 'returned data')}", flush=True)
        return data

    try:
        call("initialize", {
            "protocolVersion": "2025-03-26", "capabilities": {},
            "clientInfo": {"name": "ready-set-mail-wiki-pilot", "version": "1"},
        })
        notify("notifications/initialized")
        run = {"runId": tool("begin", root=str(root), mode="init")["runId"]}
        assert tool("submit_plan", **run, pages=[page["plan"] for page in pages])["status"] == "accepted"
        completed = set()
        for _ in pages:
            job = tool("next_page", **run)["job"]
            page_path = job.get("path") or job["page"]
            assert page_path not in completed
            page = by_path[page_path]
            target = root / page_path.lstrip("/")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text((fixture / page["body"]).read_text())
            assert tool("submit_page", **run, jobId=job["id"], claims=page["claims"])["status"] == "complete"
            completed.add(page_path)
        assert completed == set(by_path)
        assert tool("next_page", **run)["status"] == "complete"
        assert tool("finish", **run)["status"] == "complete"

        searches = []
        for page in pages:
            expected = page["plan"]["path"].lstrip("/")
            results = tool("search", root=str(root), query=page["query"], limit=5)
            ref = f"{expected}#{page['section']}"
            rank = next((i for i, hit in enumerate(results["results"], 1) if ref in hit["ref"]), None)
            assert rank, results
            print(f"query rank: {rank} ({ref})", flush=True)
            read = tool("read", root=str(root), page=expected, sections=[page["section"]], includeProvenance=True)
            assert page["evidence"] in json.dumps(read), read
            claims = read["provenance"]["claims"]
            assert any(page["evidence"] in proof["resource"] and proof["version"]
                       for claim in claims for proof in claim["evidence"])
            searches.append({"query": page["query"], "rank": rank, "search": results, "read": read})

        wiki = root / "openwiki"
        assert (wiki / ".last-update.json").is_file()
        assert (wiki / ".page-manifest.json").is_file()
        assert (wiki / ".claims").is_dir()
        assert not (wiki / ".run.json").exists()
        shutil.copytree(wiki, output / "openwiki")
        (output / "retrieval.json").write_text(json.dumps(searches, indent=2) + "\n")

        exercise_cutover(root, output, tool)
        shutil.copytree(wiki, output / "full-openwiki")

        # An update can write to the handbook and AGENTS.md, so exercise drift
        # in a second public snapshot, separate from the tree under test.
        with tempfile.TemporaryDirectory(prefix="rsm-openwiki-drift-") as directory:
            drift_root = Path(directory) / "source"
            subprocess.run(["git", "clone", "--quiet", "--shared", str(root), str(drift_root)], check=True)
            shutil.copytree(output / "openwiki", drift_root / "openwiki")
            source = drift_root / "src/llms-txt.ts"
            original = source.read_bytes()
            before = b"A person signs in in the browser"
            assert original.count(before) == 1
            source.write_bytes(original.replace(before, b"The owner signs in in the browser"))
            drift = tool("begin", root=str(drift_root), mode="update")
            assert drift["claimIssuePages"] == ["/openwiki/quickstart.md"], drift
            (output / "drift.json").write_text(json.dumps(drift, indent=2) + "\n")

    finally:
        server.stdin.close()
        server.terminate()
