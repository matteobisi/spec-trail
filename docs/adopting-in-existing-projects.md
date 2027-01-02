# Adopting SpecTrail in existing projects

Do not start by documenting the whole past. That creates a large, stale archive and delays the first useful change.

Start with the next bounded change, add only the context needed to make that change safely, and grow the record where the work touches the system.

## Principles

- **No archaeology project.** Do not reconstruct every historical decision.
- **Next change first.** Use a spec for the next medium or high-risk change.
- **Context where touched.** Document the module, data, and dependencies involved in current work.
- **Keep existing tools.** Issue tracker, CI, review process, and release process stay unless they block traceability.
- **Cut what nobody reads.** If an artifact does not help a decision, review, audit, or operation, remove it.

## First week

### Day 1: add the minimum

Copy or adapt:

- `AGENTS.md` with real build, test, and validation commands;
- `CONSTITUTION.md`, edited down to principles the team will enforce;
- `CONTEXT.md` with system boundary, users, data classification, and main dependencies;
- `SECURITY.md` with the real private reporting route;
- pull or merge request template with owner, risk, AI disclosure, evidence, and rollback fields;
- `prompts/new-feature.md` from the template, so an agent can guide the pilot change. Skip `01-project-initialization`: it is for new projects, and a brownfield repository already has answers it would ask for.

Do not copy placeholders into a real repository and leave them there. Either fill them in or delete the section.

### Days 2 to 3: choose a pilot change

Pick a real change that is:

- medium risk, not trivial and not the riskiest item in the backlog;
- bounded enough to finish in one or two weeks;
- visible to reviewers and stakeholders;
- representative of normal work.

Write one spec, by hand or by telling an agent to follow `prompts/new-feature.md`. Name owner, developer, and approver. Keep it to one or two pages.

### Days 4 to 5: run the gate

- Clarify open questions with the owner.
- Approver accepts, rejects, or requests changes before implementation.
- Record any hard-to-reverse decision as an ADR.
- Add the spec validator to CI, or run it manually if CI change needs separate approval.

## First 30 days

1. Use specs for all medium and high-risk changes. Keep low-risk work light.
2. Add ADRs only for decisions that are costly to reverse or repeatedly debated.
3. Expand `CONTEXT.md` only where current changes need shared language.
4. Link specs from review requests and release notes.
5. Review two or three completed specs with the team. Ask what helped, what was theatre, and what was missing.
6. Adjust the template. Remove fields nobody uses. Add fields only when a real review or audit needed them.
7. Decide whether the validator should block merges or only warn during the pilot.

## What to do with existing documents

| Existing material | Suggested treatment |
| --- | --- |
| Architecture wiki | Link it from `CONTEXT.md`. Move only stable boundary and glossary material into the repo. |
| Old design docs | Leave them where they are. Link the relevant one from a new spec when needed. |
| Ticket history | Do not migrate. Link tickets from specs and review requests. |
| Runbooks | Keep operational ownership clear. Link runbooks from rollout and rollback sections. |
| Compliance policies | Link the authoritative policy. Do not copy it into the repository. |
| Agent-specific instruction files | Extract neutral rules into `AGENTS.md`. Keep vendor files as thin adapters only if the team still needs them. |

## Brownfield spec tips

- State current behaviour before proposed behaviour.
- Name the modules, data stores, jobs, and external systems touched.
- Call out migration, backfill, feature flag, and rollback constraints.
- Record unknown behaviour as an open question with an owner.
- Add characterisation tests before changing poorly understood code.
- Split by vertical slice, not by database, backend, and frontend layers, where possible.

## Metrics for the pilot

Measure whether the method helps. Do not measure document volume.

Useful signals:

- time from spec draft to approval;
- reviewer reading time, estimated by the reviewer;
- number of clarification questions found before implementation;
- rework after review or release;
- escaped defects linked to misunderstood requirements;
- percentage of medium and high-risk changes with named approver before implementation;
- percentage of releases that link spec, review, tests, and rollback information;
- stale specs or context files found during review;
- team rating of usefulness after each completed change.

Warning signs:

- specs are written after the code to satisfy process;
- approver names are added without reading;
- every change is classified low risk to avoid the gate;
- templates grow after every incident and never shrink;
- agents generate long documents that humans skim;
- evidence links point to dashboards nobody can access later.

## Exit criteria for the pilot

After three to five real changes, decide explicitly:

- adopt as team standard;
- adopt with template changes;
- limit to high-risk changes only;
- stop and keep only the parts that proved useful, such as `AGENTS.md`, ADR, or review template.

Record the decision and the evidence behind it. A pilot that ends in a clear no is still useful.
