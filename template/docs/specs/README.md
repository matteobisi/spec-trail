# Specs

A spec records one significant change: why it is needed, scope and non-scope, named accountable humans, risk, verification, rollout, and rollback.

- Low risk: issue plus pull or merge request. No spec required.
- Medium risk: one short spec approved before implementation.
- High risk: spec, security and risk analysis, ADR when needed, independent approver, second reviewer, verification, and rollback.

Copy [`_template.md`](_template.md) and name the file with a four-digit sequence:

```text
0001-short-change-name.md
```

A normal spec should fit in one or two pages. Owner and developer must be named humans. Approver may be `TBD` only in draft. Approved and implemented specs need a named approver and no placeholders. High-risk approval must be independent from owner and developer.

Validate specs with the project command recorded in [`../../AGENTS.md`](../../AGENTS.md).
