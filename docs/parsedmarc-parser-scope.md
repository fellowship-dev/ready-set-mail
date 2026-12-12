# parsedmarc Parser Core — Deep Scope Analysis

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md).

## 1. Full Module File List

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#1-full-module-file-list).

## 2. Core vs Integration Classification

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#2-core-vs-integration-classification).

### Parser Core (what we care about)

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#parser-core-what-we-care-about).

### Mailbox Connectors (needed to fetch emails, not to parse them)

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#mailbox-connectors-needed-to-fetch-emails-not-to-parse-them).

### Pure Integrations (output sinks, irrelevant to parser)

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#pure-integrations-output-sinks-irrelevant-to-parser).

## 3. Core File Details

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#3-core-file-details).

### `types.py` (220 lines)

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#typespy-220-lines).

### `constants.py` (3 lines)

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#constantspy-3-lines).

### `log.py` (4 lines)

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#logpy-4-lines).

### `utils.py` (729 lines)

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#utilspy-729-lines).

### `mail/mailbox_connection.py` (33 lines)

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#mailmailbox_connectionpy-33-lines).

## 4. Key Parsing Functions in `__init__.py`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#4-key-parsing-functions-in-__init__py).

### Module-level constants

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#module-level-constants).

### `parse_aggregate_report_xml(xml, *, ...)` → `AggregateReport`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#parse_aggregate_report_xmlxml----aggregatereport).

### `_parse_report_record(record, *, ...)` → `dict`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#_parse_report_recordrecord----dict).

### `_append_parsed_record(parsed_record, records, begin_dt, end_dt, normalize)` → None

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#_append_parsed_recordparsed_record-records-begin_dt-end_dt-normalize--none).

### `_bucket_interval_by_day(begin, end, total_count)` → list of dicts

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#_bucket_interval_by_daybegin-end-total_count--list-of-dicts).

### `extract_report(content)` → str

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#extract_reportcontent--str).

### `parse_smtp_tls_report_json(report)` → `SMTPTLSReport`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#parse_smtp_tls_report_jsonreport--smtptlsreport).

### `parse_forensic_report(feedback_report, sample, msg_date, *, ...)` → `ForensicReport`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#parse_forensic_reportfeedback_report-sample-msg_date----forensicreport).

### `parse_report_email(input_, *, ...)` → `ParsedReport`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#parse_report_emailinput_----parsedreport).

### `parse_report_file(input_, *, ...)` → `ParsedReport`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#parse_report_fileinput_----parsedreport).

### `get_dmarc_reports_from_mailbox(connection, *, ...)` → `ParsingResults`

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#get_dmarc_reports_from_mailboxconnection----parsingresults).

## 5. Commit History — Core Files

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#5-commit-history--core-files).

### `__init__.py` — Very active

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#__init__py--very-active).

### `types.py` — Very stable

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#typespy--very-stable).

### `utils.py` — Moderately active

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#utilspy--moderately-active).

### `mail/__init__.py` — Stable

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#mail__init__py--stable).

### `mail/imap.py` — Moderately active

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#mailimappy--moderately-active).

### `mail/graph.py` — Active

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#mailgraphpy--active).

### `constants.py` — Active (version bumps only)

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#constantspy--active-version-bumps-only).

## 6. Core Dependencies (Parser Only)

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#6-core-dependencies-parser-only).

## 7. What We'd Need to Port to TypeScript

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#7-what-wed-need-to-port-to-typescript).

### 7a. Parser Logic

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#7a-parser-logic).

### 7b. IP/DNS Enrichment

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#7b-ipdns-enrichment).

### 7c. Type Definitions

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#7c-type-definitions).

### 7d. Key Edge Cases to Preserve

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#7d-key-edge-cases-to-preserve).

### 7e. What Can Be Dropped for TS Port

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#7e-what-can-be-dropped-for-ts-port).

### 7f. Estimated Scope

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#7f-estimated-scope).

## 8. Stability Summary

[Read in the Ready Set Mail wiki](../openwiki/handbook/docs/parsedmarc-parser-scope.md#8-stability-summary).
