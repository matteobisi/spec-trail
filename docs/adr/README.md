# Architecture Decision Records

An ADR records one significant decision, the context that forced it, the alternatives considered, and the consequences accepted.

Write an ADR when a decision is:

- costly or hard to reverse;
- likely to be questioned later;
- important for security, compliance, supplier choice, data handling, or operations;
- a constraint future changes must respect.

Do not write an ADR for routine implementation choices that are easy to change and obvious from the code.

## Naming

Use a four-digit sequence and a short kebab-case title:

```text
0001-use-markdown-and-agents-md-as-neutral-core.md
0002-choose-postgresql-for-audit-events.md
```

Copy [`0000-template.md`](0000-template.md) for a new ADR.

## Status

| Status | Meaning |
| --- | --- |
| `proposed` | Under discussion. Not yet approved. |
| `accepted` | Approved by the named decision makers. |
| `rejected` | Considered and not adopted. Keep the reason. |
| `deprecated` | No longer recommended, but not directly replaced. |
| `superseded` | Replaced by a newer ADR. Link the replacement. |

Do not rewrite history in an accepted ADR. If the decision changes, write a new ADR and mark the old one superseded.

## Index

| ADR | Title | Status |
| --- | --- | --- |
| [0001](0001-use-markdown-and-agents-md-as-neutral-core.md) | Use Markdown and AGENTS.md as the neutral core | proposed |
