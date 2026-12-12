"""Exercise an all-documentation cutover in the disposable public checkout."""
import json
import posixpath
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK = re.compile(r"(?P<start>\]\()(?![<\s])(?P<target>[^)\s]+)(?P<end>[\s)])")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")

def rewrite_links(text, old, new, routes, root, unresolved):
    fence = None

    def rewrite(match):
        raw = match["target"]
        url = urlsplit(raw)
        if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
            return match[0]
        target = posixpath.normpath(posixpath.join(posixpath.dirname(old), unquote(url.path)))
        if target not in routes and not (root / target).exists():
            unresolved.add((old, raw))
        moved = routes.get(target, target)
        relative = posixpath.relpath(moved, posixpath.dirname(new))
        if url.path.endswith("/"):
            relative += "/"
        relative = relative.replace(" ", "%20")
        suffix = raw[len(url.path):]
        return match["start"] + relative + suffix + match["end"]

    lines = []
    for line in text.splitlines(keepends=True):
        match = FENCE.match(line)
        if match:
            marker = match[1][0]
            fence = None if fence == marker else (fence or marker)
            lines.append(line)
        else:
            lines.append(line if fence else LINK.sub(rewrite, line))
    return "".join(lines)


# These copies travel in npm packages or in the installed plugin.
PACKAGE_GUIDES = {
    "packages/db/README.md", "packages/db/SCHEMA.md", "packages/db/UPGRADING.md",
    "packages/dns-checks/README.md", "packages/ui/README.md",
    "plugins/ready-set-mail/README.md", "plugins/ready-set-mail/SETUP.md",
}
# The design and product schema are discovered from the repository root by Impeccable.
DESIGN_INPUTS = {"DESIGN.md", "PRODUCT.md"}
ROOT_PAGES = {"README.md", "CONTEXT.md", "QUALITY_SCORE.md", *DESIGN_INPUTS}
PREFIXES = ("docs/", "packages/", "plugins/", "tools/")
WEB_GUIDES = {"web/PARITY.md", "web/public/brand/README.md"}
TEST_INPUTS = {
    "test/agent-memory/docs-truth.test.ts": ("docs/adr", "docs/adr/", "docs/single-sources.md", "CONTEXT.md"),
    "test/agent-memory/single-sources.test.ts": ("docs/single-sources.md",),
    "test/agent-memory/single-sources.behaviour.test.ts": ("docs/single-sources.md",),
    "test/hosted/before-all.test.ts": ("../../docs/hosted.md",),
    "test/hosted/final-points.test.ts": ("../../docs/hosted.md",),
    "test/installer/end-to-end.test.ts": ("README.md", "docs/self-hosting.md", "docs/coding-agents.md", "docs/agent-operations.md"),
}
PROBES = (
    ("docs/self-hosting.md", "Cloudflare permissions for self-hosting", "permissions", "Cloudflare"),
    ("docs/self-hosting.md", "Sign-in codes", "sign-in-codes", "SIGNIN_CODES"),
    ("docs/agent-operations.md", "First useful report", "first-useful-report", "report"),
    ("docs/agent-operations.md", "Google Postmaster is a separate owner connection", "google-postmaster-is-a-separate-owner-connection", "Postmaster"),
)


def wiki_path(old):
    return f"openwiki/handbook/{old}"


def frontmatter(body, title):
    fields = (
        "type: handbook",
        f"title: {json.dumps(title, ensure_ascii=False)}",
        "description: Ready Set Mail handbook.",
        "tags: [ready-set-mail]",
    )
    if body.startswith("---\n"):
        metadata = body.split("\n---\n", 1)[0]
        missing = [field for field in fields
                   if not re.search(r"^" + field.split(":", 1)[0] + ":", metadata, re.M)]
        return "---\n" + "".join(f"{field}\n" for field in missing) + body[4:]
    return "---\n" + "\n".join(fields) + "\n---\n" + body


def bridge(body, old, new):
    """Preserve original heading anchors and point each to its canonical section."""
    link = posixpath.relpath(new, posixpath.dirname(old) or ".")
    lines = []
    seen = {}
    fence = None
    for line in body.splitlines():
        marker = FENCE.match(line)
        if marker:
            marker = marker[1][0]
            fence = None if fence == marker else (fence or marker)
        anchor_id = re.fullmatch(r'<a (?:id|name)="([\w-]+)"></a>', line) if not fence else None
        if anchor_id:
            lines.extend((line, "", f"[Read in the Ready Set Mail wiki]({link}#{anchor_id[1]}).", ""))
        heading = re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line) if not fence else None
        if heading:
            depth, title = heading.groups()
            slug = re.sub(r"[^\w -]", "", re.sub(r"<[^>]+>", "", title.lower())).replace(" ", "-")
            count = seen.get(slug, 0)
            seen[slug] = count + 1
            anchor = f"{slug}-{count}" if count else slug
            target = f"{link}#{anchor}" if depth != "#" else link
            lines.extend((line, "", f"[Read in the Ready Set Mail wiki]({target}).", ""))
    if not lines:
        lines.extend((f"[Read in the Ready Set Mail wiki]({link}).", ""))
    if old == "README.md":
        lines[2:2] = ["[Explore the Ready Set Mail wiki](openwiki/index.md).", ""]
    return "\n".join(lines)


def check_distribution(root, output):
    """Keep shipped guides readable inside the installed package or plugin."""
    for package in ("packages/db", "packages/dns-checks", "packages/ui"):
        packed = subprocess.check_output(
            ["npm", "pack", "--dry-run", "--json", "--ignore-scripts"], cwd=root / package, text=True,
        )
        files = {file["path"] for file in json.loads(packed)[0]["files"]}
        expected = {path.removeprefix(package + "/") for path in PACKAGE_GUIDES
                    if path.startswith(package + "/")}
        assert expected <= files, (package, expected - files)

    plugin_path = output.parent / "rsm-configured-plugin"
    subprocess.run([
        "node", "tools/configure-agent-plugin.mjs", "--endpoint", "https://example.invalid/mcp",
        "--out", str(plugin_path),
    ], cwd=root, check=True)
    for filename in ("README.md", "SETUP.md"):
        assert (plugin_path / filename).read_bytes() == (root / "plugins/ready-set-mail" / filename).read_bytes()


def exercise_cutover(root, output, tool):
    files = subprocess.check_output(["git", "ls-files", "-z"], cwd=root, text=True).split("\0")
    docs = [
        path for path in files
        if path.endswith(".md")
        and (path in ROOT_PAGES or path in WEB_GUIDES or path.startswith(PREFIXES))
        and not path.endswith("/SKILL.md")
    ]
    routes = {old: wiki_path(old) for old in docs}
    unresolved = set()
    moved = {}
    for old, new in routes.items():
        previous = (root / old).read_text()
        title = next((line[2:] for line in previous.splitlines() if line.startswith("# ")), Path(old).stem)
        new_path = root / new
        new_path.parent.mkdir(parents=True, exist_ok=True)
        rebased = rewrite_links(previous, old, new, routes, root, unresolved)
        moved[new] = frontmatter(rebased, title)
        new_path.write_text(moved[new])
        if old not in PACKAGE_GUIDES | DESIGN_INPUTS:
            (root / old).write_text(bridge(previous, old, new))

    manifest_path = root / "docs/public.json"
    manifest = json.loads(manifest_path.read_text())
    original_public = manifest["public"]
    for scope in ("public", "internal"):
        manifest[scope] = [{**entry, "path": routes.get(entry["path"], entry["path"])} for entry in manifest[scope]]
    assert [entry["slug"] for entry in original_public] == [entry["slug"] for entry in manifest["public"]]
    assert {item["path"] for item in manifest["internal"]}.isdisjoint(item["path"] for item in manifest["public"])
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

    for filename, paths in TEST_INPUTS.items():
        path = root / filename
        source = path.read_text()
        for old in paths:
            prefix = "../../" if old.startswith("../../") else ""
            new = prefix + wiki_path(old.removeprefix(prefix))
            source, count = re.subn(r"(['`])" + re.escape(old) + r"(?=['`]|\$\{)", lambda m: m[1] + new, source)
            assert count, (filename, old)
        path.write_text(source)

    # Keep tracked-file discovery and the flow guard operating on the candidate tree.
    subprocess.run(["git", "add", "--", "AGENTS.md", "openwiki", "docs", "test", *ROOT_PAGES, "packages", "plugins", "tools", *WEB_GUIDES], cwd=root, check=True)
    begin = tool("begin", root=str(root), mode="update")
    assert begin["claimIssueCount"] == 0, begin
    run = {"runId": begin["runId"]}
    assert tool("submit_plan", **run, pages=[])["status"] == "accepted"
    assert tool("next_page", **run)["status"] == "complete"
    assert tool("finish", **run)["status"] == "complete"
    assert "handbook/" in (root / "openwiki/index.md").read_text()

    for old, anchor in (("README.md", "post-deploy"), ("docs/self-hosting.md", "sign-in-codes"),
                        ("docs/agent-operations.md", "installer-setup")):
        assert f"#{anchor})." in (root / old).read_text()

    check_distribution(root, output)

    probes = []
    for old, query, section, token in PROBES:
        target = routes[old]
        result = tool("search", root=str(root), query=query, limit=10)
        rank = next((i for i, hit in enumerate(result["results"], 1)
                     if f"{target}#{section}" in hit["ref"]), None)
        assert rank, (old, section, result)
        read = tool("read", root=str(root), page=target, sections=[section])
        assert token in read["sections"][0]["content"], read
        probes.append({"query": query, "page": target, "section": section, "rank": rank})
    page_manifest = json.loads((root / "openwiki/.page-manifest.json").read_text())["pages"]
    reconstituted = []
    for new, expected in moved.items():
        path = root / new
        if path.read_text() != expected:
            assert f"/{new}" not in page_manifest, new
            path.write_text(expected)
            reconstituted.append(new)
        assert path.read_text() == expected, new

    # OpenWiki also injects an instruction block. Keep the repository's own
    # instruction contract and make its public documentation entry explicit.
    agent_doc = subprocess.check_output(["git", "show", "HEAD:AGENTS.md"], cwd=root, text=True)
    for name in ("docs/adr/", *routes):
        agent_doc = agent_doc.replace(f"`{name}`", f"`{wiki_path(name)}`")
    agent_doc += "\n## Public documentation\n\nStart with the [Ready Set Mail wiki](openwiki/index.md).\n"
    (root / "AGENTS.md").write_text(agent_doc)
    subprocess.run(["git", "add", "--", "AGENTS.md", "openwiki"], cwd=root, check=True)

    (output / "cutover.json").write_text(json.dumps({
        "source": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
        "routes": routes,
        "public_website_manifest": manifest["public"],
        "package_guides": sorted(PACKAGE_GUIDES),
        "design_tool_inputs": sorted(DESIGN_INPUTS),
        "authored_pages_restored_after_openwiki_update": reconstituted,
        "unresolved_source_links": sorted(unresolved),
        "probes": probes,
    }, indent=2) + "\n")
    (output / "cutover.patch").write_bytes(subprocess.check_output(
        ["git", "diff", "--binary", "HEAD"], cwd=root,
    ))
