---
title: "Cert Expiry Watch pilot"
status: draft
risk: medium
owner: "Matteo Bisi"
developer: "Matteo Bisi"
approver: TBD
created: 2026-12-26
updated: 2026-12-26
---

# Spec: Cert Expiry Watch pilot

AI assistance: a coding agent drafted this spec, the implementation, and the tests under Matteo Bisi's direction. Matteo Bisi is the named owner and developer and remains accountable for reviewing and accepting the result. The approver is still to be named because this spec is a draft.

## Why

Certificate expiry is a small, realistic operational risk. A team needs a simple report that names the certificate, its owner, and how soon action is needed. This pilot also tests whether SpecTrail produces a readable spec and useful evidence without heavy ceremony.

## Scope

- Read a local JSON inventory of certificates with `name`, `owner`, and `expires_on`.
- Report expired certificates and certificates expiring within a configurable number of days.
- Support text and JSON output.
- Support a deterministic `--today` option for tests and repeatable reports.
- Return exit code `0` when no findings exist, `1` when findings exist, and `2` for invalid input or usage.

## Out of scope

- Network checks, TLS probing, certificate parsing, or private-key handling.
- Notifications, ticketing, scheduling, or a hosted service.
- Automatic renewal or changes to production systems.
- Storing real certificate material or secrets.

## Requirements and acceptance criteria

- R1: The tool reads either a JSON list or an object with a `certificates` list.
- R2: Each certificate must have a non-empty name, a non-empty owner, and a valid `YYYY-MM-DD` expiry date.
- R3: Findings are sorted by expiry date, then name.
- A1: Given today is 2026-12-26 and the threshold is 45 days, when the sample inventory is checked, then expired and expiring certificates are reported and the exit code is `1`.
- A2: Given all certificates expire after the threshold, when the tool runs, then it reports no findings and exits `0`.
- A3: Given malformed JSON or an invalid date, when the tool runs, then it prints an error to stderr and exits `2` without a traceback.
- A4: Given `--format json`, when findings exist, then output is valid JSON with summary counts and finding details.

## Security, privacy and compliance impact

The inventory contains certificate names, owner names, and dates. Treat a real inventory as internal operational data. It must never contain private keys, passwords, tokens, or certificate secrets.

The tool runs locally, uses only the Python standard library, and makes no network calls. Main risks are misleading output from bad inventory data and accidental disclosure of internal service names. Input validation fails closed with exit code `2`. No personal data beyond work owner names is required. No new supplier or dependency is introduced.

This pilot can support operational evidence for certificate management. It does not by itself satisfy NIS2, DORA, or CRA obligations.

## Design

One Python script with three small parts: inventory loading and validation, finding calculation, and text or JSON rendering. Dates are compared as calendar dates. A certificate expiring today is reported as expiring. The threshold is inclusive.

No ADR is needed for the pilot because the design is small and easy to replace. If the tool later gains network probing, notifications, or production integrations, that change needs a new spec and risk review.

## Alternatives considered

- Spreadsheet with manual checks: simple, but easy to forget and hard to test or run in CI.
- Full monitoring platform integration: stronger operations, but too large for a method pilot and introduces supplier and access decisions.
- TLS probing of live endpoints: useful later, but network access and target authorisation raise the risk tier.

## Tasks

- [x] Implement inventory loading and validation. Covers R1 and R2.
- [x] Implement expiry classification and sorting. Covers R3 and A1.
- [x] Implement text and JSON output with exit codes. Covers A1, A2, and A4.
- [x] Add unit tests for findings, invalid input, and JSON output. Covers A1 to A4.
- [ ] Named approver reviews this draft spec and records acceptance or requested changes.
- [ ] Decide whether the pilot stays an example or becomes a real internal tool.

## Verification and evidence

Run:

```bash
python3 -m unittest discover -s examples/pilot-cert-expiry/tests -v
python3 examples/pilot-cert-expiry/cert_expiry_watch.py \
  examples/pilot-cert-expiry/sample-inventory.json \
  --today 2026-12-26 --days 45
```

The sample command should report findings and exit `1`. Unit tests cover expired, expiring, ok, invalid JSON, invalid date, and JSON output.

## Rollout and rollback

Rollout is limited to the SpecTrail example directory. No production system is changed. Rollback is deleting or reverting the example files. If adopted for real inventory data, rollout needs an owner for inventory accuracy, a review cadence, and a decision on where reports are stored.

## Open questions

- Who will approve this pilot spec? Owner: Matteo Bisi. Needed before status moves from draft to approved.
- Should a future version create tickets or notifications, or stay a report-only tool? Owner: Matteo Bisi. Decide after team feedback.
