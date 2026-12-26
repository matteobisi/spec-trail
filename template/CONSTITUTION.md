# Constitution

Keep this to one page. Delete or rewrite any principle the team will not enforce.

1. **A human is accountable.** Every significant change names an owner and a developer. AI assistance is disclosed, and an agent never approves its own work.
2. **Process follows risk.** Low-risk work stays light. Medium-risk work has an approved spec. High-risk work adds risk analysis, independent review, verification, and rollback.
3. **Specs are readable.** A normal spec fits in one or two pages and contains testable acceptance criteria.
4. **Decisions are recorded once.** Hard-to-reverse decisions get a short ADR.
5. **Security is designed in.** Threats, data classification, access control, logging, and failure modes are considered before implementation.
6. **Dependencies are justified.** New libraries, services, and suppliers are recorded with purpose, alternatives, data impact, and exit path.
7. **Changes are reversible.** Rollout, rollback, migration, and recovery are defined before production change.
8. **Evidence beats assertion.** Tests, reviews, scans, approvals, and release records are linked from the spec or review request.
9. **The core stays vendor-neutral.** Git and Markdown carry the method. Tool-specific files are adapters, not the source of truth.
10. **Documentation stays current.** Behaviour, risk, ownership, and context changes are documented in the same review.

Project-specific principle to confirm or delete: {{PROJECT_SPECIFIC_PRINCIPLE}}
