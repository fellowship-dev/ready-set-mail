---
type: handbook
title: Maintain the public documentation
description: Edit the public handbook, synchronize shipped guides and refresh source evidence.
tags: [ready-set-mail, documentation]
---
# Maintain the public documentation

Edit the user guides, engineering notes and ADRs here in the handbook. Old Markdown paths lead to their canonical pages. Keep the release history in [CHANGELOG.md](../../CHANGELOG.md) and executable agent and flow instructions at their repository entry points.

After editing a guide shipped with npm or the agent plugin, or the design and product pages used by Impeccable, run `npm run docs:sync` and commit the generated copies. CI checks each copy against the handbook. The website reads [the publication manifest](../../docs/public.json) and publishes only its allowlisted pages. Follow the [release process](docs/releasing.md#website) to advance the website's source.

The [quickstart](../quickstart.md) has OpenWiki claims tied to source lines. Refresh it with OpenWiki in a disposable checkout. Review the generated page and its claims and index changes before committing. Preserve authored handbook pages and repository instructions. OpenWiki updates can rewrite ADR metadata or add instructions automatically.
