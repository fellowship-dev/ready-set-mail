---
type: guide
title: Ready Set Mail for contributors and agents
description: Find self-hosting, contributor guidance, and the MCP entry point for a public Ready Set Mail installation.
tags: [ready-set-mail, agents, mcp]
verified:
  - by: openwiki/0.9.0
    at: 2026-12-12T23:16:10.148Z
sources:
  - id: openwiki-source-633cdbb80d86c5c348036cdc
    resource: repo://src/llms-txt.ts
  - id: openwiki-source-0e0bfd71152c4eeb06dcb106
    resource: repo://src/mcp/discovery.ts
generated: { by: "codex", at: "2026-12-12T23:16:11.979Z" }
---
# Ready Set Mail for contributors and agents

## Discover and authorize an MCP client

Read the installation's /llms.txt. It advertises the /mcp endpoint when the installation has a configured HTTPS origin. Its authorization instructions send a person to the browser to approve domains, actions and an expiry. The documented tools read DNS and reports and can enroll a domain. DNS writes and sending mail are outside that MCP contract.

- [Coding-agent guide](handbook/docs/coding-agents.md)
- [Self-hosting and Cloudflare prerequisites](handbook/docs/self-hosting.md)
- [Agent operations and first useful report](handbook/docs/agent-operations.md)
- [Plugin setup](handbook/plugins/ready-set-mail/SETUP.md)

## Contribute to the repository

Start with the [project overview](handbook/README.md), [repository agent instructions](../AGENTS.md), and [code structure](handbook/docs/code-structure.md).
