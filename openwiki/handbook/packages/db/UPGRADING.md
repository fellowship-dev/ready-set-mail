---
type: handbook
title: "Migrations and upgrading"
description: Ready Set Mail handbook.
tags: [ready-set-mail]
---
# Migrations and upgrading

**Short version:** run `npm run migrate` **before** the new Worker serves traffic. `npm run deploy` does this for you.

```sh
git pull && npm install && npm run deploy   # builds, runs `npm run migrate`, then deploys
```

`npm run migrate` on its own runs `wrangler d1 migrations apply DB --remote` against the installation in `wrangler.local.jsonc`
(written by `npm run setup`; see [docs/self-hosting.md](../../docs/self-hosting.md)).

Local dev database: `npm run migrate:local`.

## MTA-STS on the hosted service (0024)

Migration `0024_mta_sts_hosted.sql` is additive. On `mta_sts_config`: thirteen columns for setup (`via`, `state`, `policy_host`, `ch_id`, `ch_status`, `ch_ssl_status`, `route_id`, `policy_published_at`, `mode_changed_at`, `left_enforce_at`, `last_checked_at`, `notice`, `notice_at`: how the three records got into the customer's DNS, where setup stands, the Cloudflare for SaaS custom hostname, and when each thing last changed) and three for the proof that the policy is served (`fetch_checked_at`, `fetch_ok`, `fetch_reason`: the last fetch of the policy address). On `tls_reports`: `sts_success`, `sts_failure`, `sts_failure_types` (the sessions of MTA-STS policies only; empty on old rows) and `reporter_auth`, `reporter_tier`, `reporter_identity`, `report_id` (who sent the report mail, by the rule DMARC reports use, and the replay key), plus a unique index on `(domain_id, reporter_identity, report_id)`. One new table, `mta_sts_retiring` (a policy being taken down: it serves `mode: none` until `retire_after`, then its hostname and records go; it is not a reference to `domains`, because a removed domain's rows are deleted with it), and one index. Existing rows keep working: they are `state = 'active'`, `policy_host = 'worker_route'`, their publish and mode times start at their last update, and old TLS reports have no tier, so **they no longer count as evidence for enforce** (a self-hosted server shows them as before: `REPORT_COUNTING=all`; a hosted one shows only counted reports). Apply it before serving the new Worker (the schema guard requires it). On the hosted service MTA-STS needs `POLICY_HOST_ZONE`, `POLICY_HOST_TARGET` and `POLICY_HOST_TOKEN`, and one route declared in the deploy config ([docs/hosted.md](../../docs/hosted.md), [docs/mta-sts.md](../../docs/mta-sts.md)). The hosted records no longer host MTA-STS (ADR 0021): the `hosted_domains` MTA-STS columns stay, unused. Self-hosters also get `run_worker_first: true` in `wrangler.jsonc` and need `AUTHSERV_ID` and `AUTHSERV_HEADER` for enforce (CHANGELOG).

## Report alignment (0022)

Migration `0022_report_alignment.sql` is additive: two nullable integer columns on `report_records` (`spf_aligned`, `dkim_aligned`: the receiver's own alignment verdict for the record, `policy_evaluated`, 1 aligned, 0 not) and two nullable text columns on `aggregate_reports` (`aspf`, `adkim`: the alignment modes of the policy the receiver applied, `r` or `s`). Apply it before serving the new Worker (the schema guard requires it). Nothing existing changes. Why a migration: a message fails DMARC when neither SPF nor DKIM aligns with the From domain, even if both passed, and the receiver's verdict (it depends on the record's mode and on signatures only the receiver saw) was not kept, so the failing-sources lists could not name those messages. Reports stored before this migration keep NULL there: their failing sources are listed as before, and the sender inventory still estimates alignment from the stored domains (relaxed). Domain pages show "Alignment fail" and which identifier did not align only for reports received afterwards, and for old rows the daily lifecycle run fills in (no migration `UPDATE`): rows of reports where nothing passed (all failed) and rows of reports whose raw XML is still kept (a self-host keeps raw XML 30 days by default; the hosted service keeps none) get the receiver's verdict, a few reports per run, newest first. Every other old row shows "verdict not recorded" and is never listed as failed or passing. In the columns, NULL means stored before 0022 and -1 means the backfill could not recover it (both columns); a verdict where either column is 1 is aligned, both 0 is failed, anything else is not recorded.

## Agent refresh tokens (0021)

Migration `0021_refresh_rotations.sql` is additive: one new table, `refresh_rotations` (one row per agent refresh token that was used to get a new one: the SHA-256 of the token, the grant, the first use, and the new tokens sealed with AES-GCM under a key derived from the old token). Apply it before serving the new Worker (the schema guard requires it). Nothing existing changes. It makes a refresh token usable again for 30 seconds after its first use with the same answer, so two parallel refreshes no longer end the connection; the daily job deletes rows older than 30 days. (Numbers 0017–0020 are not used on this line; a gap in the numbering is harmless.)

## Lifecycle emails (0023)

Migration `0023_lifecycle_emails.sql` is additive: three new tables and nothing changed in the existing ones. `domain_milestones` (one row per domain: when its DMARC record was first seen naming the domain's reports address, and whether a person's own read or the daily job saw it first; cascades with the domain), `email_preferences` (a person's choice per workspace for the weekly summary and tips; no row means the default for their role) and `lifecycle_sends` (every lifecycle email, claimed before it is sent so a second run cannot send it twice). Nothing is read or sent unless `MODE=saas`; self-hosters only get the new tables (and a first-report email whose sender and wording changed, see the changelog). No backfill is needed.

## SPF flattening (0025)

Migration `0025_spf_flattening.sql` is additive: fourteen nullable or defaulted columns on `spf_flatten_config` (`revision`, `lease_until`, `previous_record`, `last_attempt_at`, `last_refreshed_at`, `problem_kind`, `problem_since`, `last_error_at`, `lookups_after`, `inline_mode`, and the state of a removal that waits for a second look: `provider_state`, `pending_removed`, `pending_since`, `pending_additions`). Apply it before serving the new Worker (the schema guard requires it). Existing rows keep their values: the first daily refresh after the upgrade fills the new ones (a row without `provider_state` has nothing to compare with, so its first refresh can remove nothing). `last_flattened_at` now means "when the published record last changed". Migrations 0017, 0018 and 0020 are taken by other open changes; the numbers are not consecutive on purpose. What the job does and why: [docs/spf-flattening.md](../../docs/spf-flattening.md); the held removal: [ADR 0028](../../docs/adr/0028-a-refresh-never-removes-an-address-on-first-sighting.md).

## Billing (0016)

Migration `0016_billing.sql` is additive: one nullable column on `workspaces` (`stripe_customer_id`, unique: the workspace's Stripe Customer, created on first need) and four new tables, `billing_orders` (one purchase: an accounting record with no foreign key to workspaces or domains, so it survives deleting either; one open order per workspace, domain name and offer, enforced by a partial unique index), `billing_events` (Stripe events already seen, by id), `billing_checkout_sessions` (binds a Stripe Checkout session to the workspace and person that started it) and `billing_price_cache`. Apply it before serving the new Worker (the schema guard requires it). Nothing existing changes, and nothing is used until the hosted service has `STRIPE_SECRET_KEY` and `STRIPE_WEBHOOK_SECRET` set; a self-hosted instance never uses them. Setup (price, restricted key, webhook, customer portal): [docs/billing.md](../../docs/billing.md). Retention: [docs/data-retention.md](../../docs/data-retention.md#billing-records).

## Cloudflare import (0015)

Migration `0015_cloudflare_import.sql` is additive: ten nullable columns on `domains` (`cf_account_id`, `cf_zone_id`, `verified_at`: the Cloudflare account and zone a domain was verified through, and when; `cf_zone_name`, `cf_name_servers`: the zone's name and the name servers public DNS delegated it to, which the daily re-check compares with public DNS; `proof_checked_at`, `proof_lost_at`: when the delegation was last confirmed, and when the proof was withdrawn and the domain became unproven; `proof_attempted_at`: when the daily job last looked at the row, whatever came of it, which orders its queue so every row is reached in turn; `proof_answered_at`: when the daily job last got a real answer from public DNS for the row (rows answered in the last 30 days are its first queue, the rest share a reserved slice of every run); `proof_suspected_at`: when a re-check first saw the proof not hold, withdrawn only if a read at least 24 hours later agrees), one nullable column on `cloudflare_connection_zones` (`cf_account_name`, so Settings can name an account without calling Cloudflare) and one new table, `removed_domains` (names a person removed, so the Cloudflare import does not add them back). Apply it before serving the new Worker (the schema guard requires it). Existing rows keep their values and the new columns stay empty until a domain is next verified through a Cloudflare zone. A domain that was verified through Cloudflare before this release has no stored name servers: it is only re-checked against its connection's live zone (and the daily job records its servers when that read and public DNS agree), never downgraded for the missing record. Such a row (made by the claim Verify button of a 2.0 pre-release build, which stored `verified_via = 'cloudflare'` and nothing else) no longer blocks another workspace that proves the name by its own TXT or Cloudflare proof: it counts as unproven for that, and the holder keeps its report history read-only.

## Public reports (0014)

Migration `0014_public_reports.sql` is additive: two new tables, `public_reports` (dated free-check reports at a private link, `src/public-reports/`) and `public_report_usage` (the running counters behind their storage budgets). Apply it before serving the new Worker (the schema guard requires it). Nothing existing changes. Creating reports stays off until `PUBLIC_REPORTS_ENABLED=1`; see [docs/data-retention.md](../../docs/data-retention.md#public-domain-reports).

## Domains with an invalid sp=

No migration. From 2.0 a DMARC record whose `sp=` is not `none`, `quarantine` or `reject` is read as RFC 7489 section 6.6.3 says: receivers treat the whole record as `p=none` (or ignore it without a valid `rua=`). Earlier builds stored such a record by its `p=` (`p=reject; sp=bogus` as `reject`), so the stored rows cannot tell these domains apart. To list them on a live instance before or after upgrading, read every record name the instance has checked and test each live record (read-only):

```sh
npm run wrangler -- d1 execute DB --remote --json --command "SELECT DISTINCT COALESCE(dmarc_inherited_from, domain) AS record_at FROM domains WHERE evicted_at IS NULL AND dns_checked_at IS NOT NULL" \
  | jq -r '.[0].results[].record_at' \
  | npx tsx scripts/find-invalid-sp.ts
```

`scripts/find-invalid-sp.ts` reads names on stdin and prints `<name>  <record>` for each whose live `_dmarc` record has an invalid `sp=`, using the dashboard's own rule; names it could not read are listed on stderr. A printed name is the record's own domain or the parent its subdomains inherit from. After the upgrade the same domains are `SELECT workspace_id, domain FROM domains WHERE dmarc_issue = 'invalid_sp'` once they have been read again.

What the owner of such a domain sees: at the next daily DNS check (08:00 UTC), or as soon as the domain page is opened, the domain stops showing its `p=` (for `p=reject` it read as Verified) and shows "Needs attention" at Level 0, with "At _dmarc.<domain>, sp=<value> is not a valid policy, so receivers treat the whole record as p=none. Fix sp= or remove it." and the next step "Fix sp= at _dmarc.<domain>". The DMARC wizard asks for that fix and offers no policy change. No email is sent. Once `sp=` is fixed or removed, the next check shows the record's real policy.

## Reports connected at

Migration `0011_reports_connected_at.sql` is additive: one nullable `domains.reports_connected_at` column, set when a hosted domain's reports are connected to the fixed report address and cleared when they are disconnected. Apply it before serving the new Worker (the schema guard requires it). Existing rows stay NULL.
## DMARC enforcement level

Migration `0012_dmarc_enforcement.sql` is additive: nullable `domains.dmarc_p`, `domains.dmarc_sp` and `domains.dmarc_rua` columns (the governing DMARC record's p=, sp= and whether it sends reports here); the existing `domains.dmarc_pct` column is now written by each DNS check. Apply it before serving the new Worker (the schema guard requires it). Until a domain is read from DNS again its enforcement level is shown as not known yet.

## Terms acceptance

Migration `0013_terms_acceptance.sql` is additive: nullable `users.terms_accepted_at` and `users.terms_version` columns, set when a hosted account's emailed code proves its address after the sign-up form showed the terms. Apply it before serving the new Worker (the schema guard requires it). Existing accounts and self-hosted accounts stay NULL. Sign-in codes use the existing `verifications` table; no other table changes.

## Settled claims

Migration `0009_claim_settled.sql` is additive: two nullable `domain_claims` columns (`settled_at`, `settled_domain_id`). Apply it before serving the new Worker (the schema guard requires it). Existing claims stay open.

## Intake hardening (0010)

Migration `0010_intake_hardening.sql` is additive: nullable `aggregate_reports` columns (`ingest_token`, `record_count`, `reporter_auth_reason`, `reporter_tier`, `reporter_known_as`, `reporter_identity`), the tables `intake_quota`, `workspace_storage` (separate counted and uncounted record counters), `intake_failures`, `intake_drops` and `reporter_candidate_days`, and indexes. Apply it before serving the new Worker (the schema guard requires it; `0009` and any other lower-numbered migration are applied first, in name order). Existing reports keep working. **Behaviour change:** report ids are stored as `<reporter identity>|<id>` for every new report; older plain ids are still recognised as duplicates. Rows stored before this migration have `reporter_tier` NULL and **stop counting in `registry` mode** (no hosted report exists yet, so nothing is lost there; self-host keeps `REPORT_COUNTING=all`). Also: on `MODE=saas` only reports from a known reporter whose email authenticated (`reporter_tier = 'counted'`) feed the numbers (`REPORT_COUNTING=registry`); self-host keeps counting everything (`REPORT_COUNTING=all`). `workspace_storage` is filled by the daily retention job (5 workspaces per run) for data stored before this migration.

## DNS check time

Migration `0008_dns_checked_at.sql` is additive: one nullable `domains.dns_checked_at` column. Apply it before serving the new Worker (the schema guard requires it). Existing domains stay NULL ("Not checked yet" on the overview) until the next daily cron or a visit to the domain's setup page reads their DNS.

## Access and metrics upgrade

Migrations `0006_access_grants.sql` and `0007_metrics.sql` are additive. Apply them before serving the new Worker. `0006` revokes legacy broad `api_keys` while preserving their rows, existing users/memberships, domains and report history; it adds products, mappings, principals, grants and hashed credentials. `0007` adds Google connection/observation storage. This upgrade does not require a data reset.

Existing owners sign in and issue replacement finite product/domain/action grants and one-time `ias_…` credentials through Settings. Old `ia_…` keys and `API_KEY` environment authority no longer authenticate. Test each integration's permitted report and sibling-resource denial before declaring the conversion complete. See [agent operations](../../docs/agent-operations.md#upgrade-from-broad-prelaunch-keys) for namespace/origin setup, private bootstrap custody and rotation. Do not use the historical pre-baseline boundary below as a reason to recreate a current database.

## Installs from v1.2.0 and earlier cannot be upgraded in place

On 2026-10-22 the migration history was **squashed into a single baseline** (`migrations/0001_baseline.sql`), and the tenant
concept was renamed from "account" to **workspace** in the same change (`workspaces`, `workspace_id`, `ws_default`). The
v1.2.0 release (March 2026) and earlier recorded different migration files in `d1_migrations` (`0001_initial.sql` to
`0004_monitor_subscriptions.sql`) and changed further tables from the Worker at runtime (`src/db/migrate.ts`, since removed).
Running `npm run migrate` against such a database would try to apply the new baseline on top of the old tables and fail; there
is no adoption or repair step that converts one into the other.

To move a v1.x installation to the current release:

1. Keep the old Worker running and, from the old installation's checkout, export its database:
   `npx wrangler d1 export <old database name> --remote --output v1-backup.sql` (v1.x named it `inbox-angel` unless you changed it). <!-- @legacy-name: the v1.x database name -->
   Keep that file: it is the only copy of the old report history once you remove the old installation.
2. Install the current release next to it under a new name: `npm run setup -- --name <new name>`.
3. Become the owner of the new instance, add your domains again, and point each domain's DMARC `rua` at the new reports address.
4. When reports arrive at the new instance, remove the old Worker and database.

Nothing from the v1.x database is imported: report history, users, settings, the audit log and alert subscriptions start fresh, and
old `ia_…` keys do not work (issue `ias_…` credentials). The export is a SQL dump; load it into SQLite to read it
(`sqlite3 v1.db < v1-backup.sql`). What changed in 2.0: [CHANGELOG.md](../../../../CHANGELOG.md).

`migrations/0001_baseline.sql` creates the complete original schema (later files are additive; see each file) and the implicit workspace `ws_default`.

## How it works

* `wrangler d1 migrations apply` runs the unapplied files in `/migrations` in name order, each in one transaction, and records
  them by file name in `d1_migrations`. `npm run migrate` is a thin wrapper around it.
* The Worker never changes the schema. On startup it checks that `REQUIRED_MIGRATION` (`src/ready.ts`: the newest migration
  this build depends on) is recorded in `d1_migrations`; if not it answers `503` with "Database schema is out of date … run
  `npm run migrate`" (cron and email handlers log the same message; the email handler also throws, so senders retry later).
* `test/schema-drift.test.ts` and `test/drizzle-baseline.test.ts` fail if `src/schema.ts` and `/migrations` disagree.

## Adding a migration

See [SCHEMA.md](SCHEMA.md#2-changing-the-schema). Never edit a released migration; add a new numbered file and bump `REQUIRED_MIGRATION`.
Prefer additive changes (new tables, nullable or defaulted columns) so the old Worker keeps running while you migrate.

## Rollback

Take a backup first: `npm run wrangler -- d1 export DB --remote --output backup.sql`. The old Worker may not run against a newer
schema, so roll back by restoring the backup together with the previous Worker version.

## Requirements

* A Node version supported by the root `package.json` engines (22.22.2+, 24.15.0+ on the 24 line, or 26+).
* `wrangler` ≥ 4.
