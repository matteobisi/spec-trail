# Specs

A spec records one significant change: why it is needed, scope and non-scope, named accountable humans, risk, verification, rollout, and rollback.

- Low risk: issue plus pull or merge request. No spec required.
- Medium risk: one short spec approved before implementation.
- High risk: spec, security and risk analysis, ADR when needed, independent approver, second reviewer, verification, and rollback.

Copy [`_template.md`](_template.md) and name the file with a four-digit sequence, or tell a coding agent to follow [`../../prompts/new-feature.md`](../../prompts/new-feature.md) and draft it from a short interview:

```text
0001-short-change-name.md
```

A normal spec should fit in one or two pages. Owner and developer must be named humans. Approver may be `TBD` only in draft. Approved and implemented specs need a named approver and no placeholders. High-risk approval must be independent from owner and developer.

See the [workflow](../workflow.md) for risk tiers and gates. Validate specs
with the included validator, from any directory:

```bash
python3 tools/validate_specs.py
```

Placeholder markers are `TODO` (case-sensitive, so "Todo" is an ordinary
word), `TBD` outside allowed fields, `{{...}}`, and `<placeholder ...>`.
CLI syntax such as `"<title>"` is not a placeholder.
