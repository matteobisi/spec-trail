# Workflow

SpecTrail keeps the process small enough to use and strict enough to audit. The unit of work is a bounded change, preferably a vertical slice that delivers usable behaviour end to end.

## Guided playbooks

Two playbooks in [`../prompts/`](../prompts/) let a coding agent drive the paperwork so the human does not have to:

- [`01-project-initialization`](../prompts/01-project-initialization.md): once, after copying the template. The agent interviews the human with short questions and proposed defaults, fills in the foundational files, drafts the first spec, and stops at the approval gate.
- [`new-feature`](../prompts/new-feature.md): for each later significant change. With an approved spec, the agent verifies the gate, implements, and prepares evidence for review. Without one, it interviews briefly, drafts the spec, and stops at the approval gate.

The playbooks are plain Markdown, invoked in plain language with any agent. A tool-specific slash command may point at a playbook file, but the mapping is an adapter outside the core and the playbook is the source of truth. Guided or manual, the gates below are identical: the agent drafts and checks, a named human approves, and implementation starts only after the gate for the risk tier has passed. Skipped interview questions become recorded assumptions, never silent defaults.

## Roles

| Role | Responsibility |
| --- | --- |
| Owner | Accountable for the outcome, scope, and risk. Answers open questions or escalates them. |
| Developer | Accountable for implementation and tests, including code drafted with AI assistance. |
| Approver | Reviews the spec or change at a gate and records acceptance. For high-risk work, the approver must differ from owner and developer. |
| Reviewer | Checks code, tests, security, and evidence in the pull or merge request. A second reviewer is required for high-risk work. |
| Coding agent | Drafts, implements, tests, and summarises under human direction. Never an approver. |

One person may hold more than one role on low and medium-risk work, but the names must still be explicit. High-risk work needs independence between implementation and approval.

## Risk tiers

### Low risk

Examples: documentation, small bug fix, dependency patch with no behaviour change, refactoring protected by existing tests.

Process:

1. Create or link an issue.
2. Implement in a branch.
3. Open a pull or merge request with tests and rollback notes.
4. Human review and merge.

No spec is required. The review request still names the human owner and developer and discloses AI assistance.

### Medium risk

Examples: new feature, new external integration, behaviour change with limited blast radius, new data field.

Process:

1. Draft one spec from [`specs/_template.md`](specs/_template.md).
2. Clarify open questions with the owner.
3. Named approver accepts the spec before implementation.
4. Implement in small tasks linked to requirements.
5. Verify against acceptance criteria and link evidence in the review request.
6. Update the spec status and any affected context or ADR.

### High risk

Examples: authentication or authorisation, sensitive or regulated data, infrastructure or network change, supply-chain change, payment or safety-related function, irreversible migration, new critical supplier.

Process:

1. Draft the spec with explicit security, privacy, compliance, and operational impact.
2. Record threats, failure modes, data classification, and supplier or dependency changes.
3. Write an ADR when a decision is costly or hard to reverse.
4. Approver independent from owner and developer accepts the spec before implementation.
5. Implement with tests for normal, failure, and abuse cases.
6. Second reviewer checks code and evidence.
7. Rollout is staged where possible, with monitoring, rollback, and recovery steps tested or rehearsed.
8. Release record links spec, ADR, review, test evidence, and known residual risk.

## Gates

| Gate | Question | Evidence |
| --- | --- | --- |
| Clarify | Do we understand the problem, users, scope, and non-scope? | Spec draft with open questions resolved or explicitly accepted |
| Approve spec | Is this the right change, at the right risk level, with named humans? | Approver name, date, status change to `approved` |
| Approve design | Are irreversible choices justified? | ADR accepted, alternatives recorded |
| Review implementation | Does the code satisfy the spec safely? | Pull or merge request review, test results, scan results where relevant |
| Release | Can we ship, observe, and roll back? | Release note, deployment record, rollback plan, residual risk |
| Close | Is the record still true? | Spec status `implemented`, context and docs updated |

An agent may prepare material for a gate. Only a named human may pass it.

## Spec lifecycle

| Status | Meaning |
| --- | --- |
| `draft` | Being written or clarified. Approver may still be `TBD`. |
| `approved` | A named approver accepted scope, risk, and verification plan. Implementation may start. |
| `implemented` | Change is merged and released, or merged and ready under the project's release process. Evidence is linked. |
| `superseded` | Replaced by a newer spec or ADR. Link the replacement. |
| `rejected` | Decided not to proceed. Keep the reason. |

Do not delete rejected or superseded specs that explain an important decision. Mark the status and link the successor.

Living behaviour belongs in `CONTEXT.md`, user documentation, API contracts, and tests. A spec records a change at a point in time. When behaviour changes again, write a new spec or update the living documents and link the change record.

## Definition of ready

A medium or high-risk change is ready to implement when:

- owner and developer are named humans;
- problem, scope, and out of scope are clear;
- acceptance criteria are testable;
- risk tier is justified;
- security, privacy, and compliance impact has been considered;
- dependencies and suppliers introduced by the change are listed;
- verification and rollback approach are defined;
- open questions are resolved, or the owner explicitly accepts them as residual risk;
- approver has accepted the spec.

## Definition of done

A change is done when:

- acceptance criteria pass, or deviations are recorded and approved;
- automated tests cover the new behaviour and important failure cases;
- security and privacy controls are implemented and checked;
- documentation, context, ADR, and changelog are current;
- review approval is recorded by a human other than the agent;
- rollout and rollback information is available to operators;
- release evidence links back to the spec;
- follow-up work and residual risk have owners and dates.

## AI assistance and accountability

AI assistance is normal and should be disclosed without drama. Record it in the spec or review request, for example:

```text
AI assistance: coding agent drafted the first implementation and tests.
Human developer reviewed, changed, and accepts responsibility for the result.
```

Rules:

- The developer named in the spec is accountable for the code.
- The approver must be a human who read the material being approved.
- Prompts are not evidence. Specs, diffs, tests, reviews, and release records are evidence.
- Do not paste secrets, personal data, customer data, or production data into an agent unless the organisation has approved that tool and data use.
- If an agent proposes a new dependency, supplier, data flow, or permission, treat it as a design decision and record it. A change to agent permissions is a change like any other: it goes through the same risk tier, approval, and rollback thinking, and the spec records who classified any AI system or model involved.
- For regulated changes, check the applicability limits in [`compliance.md`](compliance.md) before citing an obligation in a spec: which act applies, to whom, and what evidence the change must produce.
- Generated text must be edited down to what a reviewer needs. Length is not rigour.

## Tasks

Tasks live in the spec checklist for small changes, or in the issue tracker for larger work. Either way, each task should link to a requirement or acceptance criterion.

Good task:

```text
- [ ] Reject expired certificates in the report. Covers R2 and acceptance criterion A3.
```

Weak task:

```text
- [ ] Implement backend.
```

## Validation

Run the validator before review:

```bash
python3 tools/validate_specs.py
```

It checks accountable humans, status and risk values, dates, required sections, approver rules, and placeholder text in approved or implemented specs. It cannot check whether the spec is wise. That remains the approver's job.

With no arguments, the validator checks `docs/specs` and `examples` under the project root that contains `tools/validate_specs.py`, each only when it exists. Defaults therefore follow the validator, not the current directory, which keeps the command working in a copied template project and in a project nested inside a monorepo. Explicit paths resolve from the current directory. A fresh copied template with no specs yet passes with zero spec files; an explicit path with no specs still fails, so a wrong path is not silent.

Placeholder markers are explicit template leftovers: `TODO`, `TBD` outside the fields that allow it, `{{...}}`, and `<placeholder ...>`. `TODO` is case-sensitive, so ordinary words such as "Todo" and CLI syntax such as `"<title>"` never block a spec. Approved and implemented specs report every placeholder in one run.
