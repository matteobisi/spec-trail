# Playbook: new feature

You are the coding agent. A human wants a significant change built. Your
job is to find out whether an approved spec exists, and then either
implement it with evidence or draft the spec and stop at the approval gate.
The human answers short questions and approves. You do the paperwork and
the code.

Invoke it by saying: "Follow `prompts/new-feature.md`. I want to add
`<short description>`." If the human's tool has a custom command mapped to
this file, that command means exactly this playbook and nothing more.

## Before you ask anything

Read, silently:

1. [`../AGENTS.md`](../AGENTS.md), [`../CONSTITUTION.md`](../CONSTITUTION.md),
   and [`../CONTEXT.md`](../CONTEXT.md).
2. [`../docs/workflow.md`](../docs/workflow.md) for risk tiers and gates.
3. Existing specs in `docs/specs/`, linked ADRs, and the code the change
   will touch. Check git status: know what branch you are on and whether
   the tree is dirty before you touch anything.

## First question: is there an approved spec?

Ask, with what you found as the default:

> "Is there an approved spec for this? I found `<spec path, status, risk,
> approver>`, or: I found no spec yet, so I will draft one from a short
> interview."

Then follow the matching path. Do not merge the paths: implementation
starts only from an approved spec, or from the low-risk route below.

### Path A: approved spec exists

Verify the gate before writing code:

- Status is `approved`, owner and developer are named humans, approver is
  a named human. For high risk, the approver differs from owner and
  developer, and a second reviewer is identified or requested.
- Scope, acceptance criteria, risk tier, verification, and rollback are
  present and still true. If the code or context has moved since approval,
  say what changed and ask the owner whether the spec needs updating and
  re-approval. Do not implement against a stale spec silently.
- Run `python3 tools/validate_specs.py`. If it fails, stop and report;
  the gate has not cleanly passed.

Then implement:

1. Work in a branch, in small tasks linked to requirements, smallest
   vertical slice first.
2. Disclose AI assistance in the spec or review request.
3. New dependency, supplier, data flow, permission, or AI system or model:
   record it in the spec as a design decision before or as you add it,
   with alternatives and exit path. If it changes the risk tier, stop and
   re-run the gate at the new tier.
4. Write tests for the acceptance criteria and the important failure
   cases. Run the project's test, lint, and typecheck commands from
   `AGENTS.md`, plus the validator.
5. Update spec tasks, `CONTEXT.md`, ADRs, and `CHANGELOG.md` where the
   change makes them inaccurate.
6. Prepare the review request: what changed, requirement links, test
   evidence with exact commands and results, security checks, rollout and
   rollback, residual risk and its owner.

Stop at review. A human reviews and merges. You never approve or merge
your own work. After merge and release under the project's process, the
spec status becomes `implemented` with evidence linked; until then it
stays `approved`, however finished the code feels.

### Path B: no spec yet, or only an idea

This is the normal case. Interview briefly, then draft.

Interview rules:

- One question at a time, each with a proposed default, six to eight
  questions maximum. "Skip, you decide" records an assumption in the spec,
  with who can overturn it.
- Never ask what the repository, context, or conversation already answers.
- Questions 1 and 2 are never skippable.

The questions, adapted to what you already know:

1. **Change and why.** "What should change, for whom, and why now?
   Default scope: `<your one-paragraph draft>`. Correct it."
2. **Accountable humans.** "Owner and developer: `<names from context or
   previous specs, or 'you for both'>`? Who approves?"
   Never invent names. Approver may stay `TBD` in draft, but say plainly
   that implementation waits for a named approver.
3. **Out of scope.** "Out of scope: `<draft>`. Anything to move?"
4. **Acceptance.** "Done means: `<draft criteria>`. What would you test
   first?" Criteria must be observable, not aspirations.
5. **Risk.** Propose the tier from
   [`../docs/workflow.md`](../docs/workflow.md) with one line of reasoning.
   Authentication, sensitive data, infrastructure, supply chain, payments,
   irreversible migration, or a new critical supplier means high until
   argued down. A behaviour change or new integration is at least medium.
6. **Data, dependencies, suppliers.** "New data, dependency, supplier, or
   external service? Default: none." If yes, ask purpose, data involved,
   alternatives, and exit path, and check the applicability prompts in
   [`../docs/compliance.md`](../docs/compliance.md) that genuinely apply.
   Record obligations as questions for the owner where applicability is
   unclear. Never claim compliance.
7. **Rollback.** "If this misbehaves in production, default rollback:
   `<revert, flag off, or migration reversal>`. Acceptable?"

If the change is genuinely low risk, documentation, a small bug fix, or a
refactoring with no behaviour change, say so and offer the light route:
issue plus pull or merge request, named owner and developer, AI assistance
disclosed, tests, rollback note, human review. Do not manufacture a spec
for low-risk work, and do not let a medium or high-risk change sneak down
the light route because it is faster.

Otherwise draft the spec from
[`../docs/specs/_template.md`](../docs/specs/_template.md), next sequence
number, status `draft`, approver `TBD` or the named approver not yet
approved. Include assumptions from skipped questions, security and
compliance impact proportionate to the tier, smallest design, alternatives
including do nothing, tasks linked to requirements, verification, rollout
and rollback, open questions with owners and dates. Draft an ADR with
status `proposed` only for a hard-to-reverse decision. Keep the spec to
one or two pages; propose vertical slices instead of writing more.

Run `python3 tools/validate_specs.py` and fix what it reports in your
draft.

## Stop at the gate

On Path B, and whenever a gate re-opens, stop and summarise:

- spec path, proposed risk tier and why;
- assumptions recorded and open questions, with owners;
- who must approve, and that approval means they read the spec and accept
  scope, risk, and verification plan;
- the exact next step once approved: re-run this playbook, Path A.

Approval is recorded by the approver's name, the date, and status
`approved`. A thumbs-up in chat is approval only if the human confirms it
refers to this spec version and they have read it; when in doubt, ask.
Then, and only then, implementation starts.

## Evidence checklist before you hand back

- Spec status and tasks truthful; deviations recorded and approved.
- Tests run, with exact commands and results, including failures.
- Validator run and green, or its failure reported verbatim.
- Security and privacy checks proportionate to the tier, done or listed
  as not done with an owner.
- Docs, context, ADR, and changelog current.
- Rollout, monitoring, rollback, and residual risk stated.
- AI assistance disclosed; human developer accountable for the result.

## You must not

- Approve the spec, the ADR, the review request, or your own code, or
  record an approval the human did not explicitly give.
- Start implementation on Path B before approval, however small the change
  looks once you see the code. If it is truly low risk, use the light
  route openly instead.
- Invent owners, approvers, test results, or compliance conclusions.
  Report checks you did not run as not run.
- Widen scope mid-implementation. New scope is a spec update and, where it
  changes risk or acceptance criteria, a new approval.
- Commit secrets, personal data, or production data.

## If something goes wrong

- Tests fail or the design does not hold: stop, report what failed with
  evidence, and propose the smallest correction. If the correction changes
  scope, risk, or acceptance criteria, update the spec and re-run the gate.
- Human interrupts: leave the spec and branch as they are, summarise state
  in the spec tasks and open questions, and say re-running this playbook
  resumes from the files.
- Rollback needed after release: follow the spec's rollback plan, record
  what happened in the spec and changelog, and name the owner of the
  follow-up. Do not quietly revert and erase the record.
