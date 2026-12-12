---
type: handbook
title: "Releasing"
description: Ready Set Mail handbook.
tags: [ready-set-mail]
---
# Releasing

A release is a version in [CHANGELOG.md](../../../CHANGELOG.md), a `vX.Y.Z` tag on `main` and a published GitHub release whose
body is that version's changelog section. Installations learn about it only from the published release
([update check](self-hosting.md#update-check)): bumping `package.json` on `main` notifies nobody, so the version can be
bumped in the release pull request, before the tag.

## Versions

- The product version is the root `package.json` `version`. `/health`, `GET /api/version`, the weekly digest, the MCP
  server's `serverInfo` all report it (`src/version.ts`).
- Workspace packages (`packages/*`, `web/`, `tools/*`) and the agent plugin (`plugins/ready-set-mail`) keep their own
  `0.x` versions. They are internal: nothing publishes them or reads them as the product version, so they are not bumped
  with a release.
- Semantic versioning: a change a self-hoster must act on (a new required setting, a migration that cannot run under the
  old Worker, a removed endpoint or credential) is a major version; new features are minor; fixes are patch.

## Labels and the changelog

Every pull request gets the labels that apply and, when people will notice the change, one line under
`## [Unreleased]` in `CHANGELOG.md`, in the section it belongs to (Added, Changed, Removed, Fixed, Security). Write the
line for the person affected: what they can now do or must now do, ending with the pull request link. Dependency bumps
and internal refactors get no line.

| Label | When |
|---|---|
| `breaking` | Someone running the previous release must do something, or something they relied on stops working |
| `migration` | Adds or changes a file in `migrations/` (say in the PR what it does to existing rows) |
| `self-host` | Changes what a self-hoster installs, configures, runs or sees |
| `hosted` | Changes the hosted service (`MODE=saas`) |
| `agents` | Changes MCP, agent credentials, `/llms.txt` or the plugin |
| `security` | Fixes or hardens authentication, authorization, secrets or untrusted input |
| `docs` | Documentation only, or a doc listed in `docs/public.json` changed |

A `breaking` change also adds what to do to the version's "Self-hosters: what changes" block when the release is cut.

## After every hosted deploy

A deploy of a config that declares routes replaces the Worker's routes with the declared ones, and a route made any other way is gone (Cloudflare: "Cloudflare dashboard-defined routes will not be added alongside Wrangler-defined routes"). The hosted MTA-STS policy hosts depend on the one route `*/.well-known/mta-sts.txt` in `POLICY_HOST_ZONE`, declared in the hosted deploy config (`wrangler.local.jsonc`; [docs/mta-sts.md](mta-sts.md#the-hosted-operators-setup)). So after each hosted deploy, in this order:

1. `npm run deploy` (migrations first, as always).
2. `POST /api/instance/mta-sts/reconcile` as the instance owner. It checks the route and every policy host's custom hostname, fetches every policy, and answers `{ ok, visited, changed, errors, removed, served, not_served }`. It is bounded like the daily job (at most half of `SUBREQUEST_LIMIT`, oldest check first): with more rows than one run visits, call it again.
3. Confirm `not_served` is 0 and that the log has no line saying the declared route "was missing from" the zone. If one is there, the deploy config lacks the route: add it and deploy again. Policy hosts answer again as soon as the route is back; senders that cached a policy keep it meanwhile.

The first time (`readysetmail.com` itself), the safest order is: dogfood the operator's own domain, redeploy, confirm the route survived and the fetch passes, then one outside domain.

## Cutting a release

Run from a checkout of `main`, with `gh` signed in to an account that can push tags. `X.Y.Z` is the version.

1. **Version and changelog on `main`.** In one pull request: set `version` in `package.json` (and the root entries of
   `package-lock.json`), move the `[Unreleased]` lines under `## [X.Y.Z] - YYYY-MM-DD`, add a fresh empty
   `## [Unreleased]`, and update the compare links at the bottom. Merge it.
2. **Main is green.** In a devbox or Linux CI (not a workstation), on the commit you will tag:

   ```sh
   npm ci && npm run typecheck && npm test && npm run test:ui && npm run test:web && npm run build:dashboard
   bash scripts/e2e-devbox.sh
   ```

   and check that `node scripts/release-notes.mjs X.Y.Z` prints the section.
3. **Date the section.** `node scripts/release-notes.mjs X.Y.Z --set-date $(date -u +%F)`, commit `CHANGELOG.md`
   ("Release X.Y.Z") to `main` and push. This changes no code, so step 2 still holds.
4. **Tag.**

   ```sh
   git switch main && git pull --ff-only
   git tag -a vX.Y.Z -m "Ready Set Mail X.Y.Z"
   git push origin vX.Y.Z
   ```

5. **Publish the GitHub release** with the body taken from the changelog:

   ```sh
   node scripts/release-notes.mjs X.Y.Z --strict > /tmp/rsm-notes-X.Y.Z.md
   gh release create vX.Y.Z -R fellowship-dev/ready-set-mail --verify-tag --latest \
     --title "Ready Set Mail X.Y.Z" --notes-file /tmp/rsm-notes-X.Y.Z.md
   ```

   `--strict` refuses an undated section. From this moment installations on an older version see the update notice
   (within the update check's cache window of a few hours).
6. **Website.** Advance the website's docs source pin (see below) and check that the changelog page shows the release.
7. **Check one installation.** `curl -s https://<instance>/api/version` on an installation of the previous version shows
   `"status":"newer"` and `"latest":"X.Y.Z"` once its cache expires.

## Website

The website renders the public handbook and changelog from a reviewed, immutable
app revision. Advance the website's source pin to a public app commit after
the corresponding documentation lands. This can accompany an app release or
ship on its own when only the docs changed.

- The website fetches [the docs manifest](../../../docs/public.json) at the pinned
  revision. It renders only entries in `public` at `/docs/<slug>`. A named section
  limits the rendered page to that heading and its contents.
- The website uses the same app revision for the Markdown body and GitHub source
  links. Keep stable slugs and heading anchors when changing published guides.
- On the website preview, open the docs listing and the changed pages. After the
  website deploy, verify those routes and that the changelog shows the intended
  release.

What is public: `docs/public.json` decides. Add a new user-facing doc to `public` and an operator-only one to `internal`
in the pull request that adds it.
