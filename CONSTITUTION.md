# Constitution

These principles are deliberately few and testable. A principle that nobody enforces should be removed or rewritten.

1. **A human is accountable.** Every significant change names an owner and a developer. AI assistance is disclosed, and an agent never approves its own work.
2. **Process follows risk.** Low-risk work stays light. Medium-risk work has an approved spec. High-risk work adds risk analysis, independent review, verification, and rollback.
3. **Specs are readable.** A normal spec fits in one or two pages, states scope and non-scope, and contains acceptance criteria a reviewer can test.
4. **Decisions are recorded once.** Hard-to-reverse decisions get a short ADR. The same decision is not copied into several documents.
5. **Security is designed in.** Threats, data classification, access control, logging, and failure modes are considered before implementation, not after release.
6. **Dependencies are justified.** New libraries, services, and suppliers are recorded with purpose, alternatives, data impact, and exit path.
7. **Changes are reversible.** Rollout, rollback, migration, and recovery are defined before production change. Irreversible steps need explicit approval.
8. **Evidence beats assertion.** Tests, reviews, scans, approvals, and release records are linked from the spec or review request.
9. **The core stays vendor-neutral.** Git and Markdown carry the method. Agent, IDE, and hosting-platform files are thin adapters, never the source of truth.
10. **Documentation stays current.** If code, behaviour, risk, or ownership changes, the affected spec, context, ADR, or runbook changes in the same review.
