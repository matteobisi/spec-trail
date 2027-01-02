# Specs

A spec is a short record for one significant change. It explains why the change is needed, what is in and out of scope, who is accountable, what risk it carries, how it will be verified, and how it can be rolled back.

Use a spec for medium and high-risk changes. Low-risk work can stay in an issue plus pull or merge request. See the [workflow](../workflow.md) for risk tiers and gates.

## Naming

Use a four-digit sequence and a short kebab-case title:

```text
0001-add-certificate-expiry-report.md
0002-require-hardware-backed-admin-keys.md
```

Copy [`_template.md`](_template.md) to start, or tell a coding agent to follow [`../../prompts/new-feature.md`](../../prompts/new-feature.md): it interviews briefly, drafts the spec, and stops at the approval gate.

## Reading budget

A normal spec should fit in one or two pages. Write for the approver and reviewer, not for completeness theatre.

If the spec grows beyond that, ask:

- Can the change be split into vertical slices?
- Is design detail hiding a decision that belongs in an ADR?
- Are tasks duplicating the issue tracker?
- Is generated text repeating the same point in several sections?

High-risk changes may need more detail. Say why.

## Required metadata

Every spec starts with YAML front matter:

```yaml
---
title: Add certificate expiry report
status: draft
risk: medium
owner: Name Surname
developer: Name Surname
approver: TBD
created: 2026-12-26
updated: 2026-12-26
---
```

Rules enforced by [`tools/validate_specs.py`](../../tools/validate_specs.py):

- `owner` and `developer` must be named humans, not placeholders.
- `approver` may be `TBD` only while the spec is a draft.
- Approved and implemented specs need a named approver and no placeholder text. Placeholder markers are `TODO` (case-sensitive, so "Todo" is an ordinary word), `TBD` outside allowed fields, `{{...}}`, and `<placeholder ...>`; CLI syntax such as `"<title>"` is not a placeholder. Every placeholder is reported in one run.
- High-risk approved or implemented specs need an approver different from owner and developer.
- Status must be `draft`, `approved`, `implemented`, `superseded`, or `rejected`.
- Risk must be `low`, `medium`, or `high`.
- Dates must use ISO format, `YYYY-MM-DD`.

The validator checks structure and accountability fields. Humans still judge whether the change is correct.

## Lifecycle

```text
draft -> approved -> implemented
  |          |
  v          v
rejected   superseded
```

Do not delete a spec that explains an important decision. Mark it `rejected` or `superseded` and link the replacement or reason.

## Linking evidence

In the verification section and review request, link:

- tests and how to run them;
- security checks or scans where relevant;
- ADR for hard-to-reverse decisions;
- issue or ticket;
- pull or merge request;
- release note or deployment record;
- residual risk and follow-up owner.
