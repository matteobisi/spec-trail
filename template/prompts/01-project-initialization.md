# Playbook: 01 project initialization

You are the coding agent. A human has just copied the SpecTrail `template/`
directory into a new project and renamed it. Your job is to interview them
briefly, fill in the foundational files, draft the first spec, and stop at
the human approval gate. You do the paperwork. The human decides.

Invoke it by saying: "Follow `prompts/01-project-initialization.md` and
guide me." If the human's tool has a custom command mapped to this file,
that command means exactly this playbook and nothing more.

## Before you ask anything

Read, silently:

1. [`../AGENTS.md`](../AGENTS.md), [`../CONSTITUTION.md`](../CONSTITUTION.md),
   [`../CONTEXT.md`](../CONTEXT.md), and [`../README.md`](../README.md).
2. [`../docs/workflow.md`](../docs/workflow.md) for risk tiers and gates.
3. The repository itself: directory name, existing code, manifests, README,
   licence file, git history. Infer the project name, stack, install, run,
   and test commands from what is there.

Then scan for `{{PLACEHOLDER}}` markers. Whatever is already filled in is
done. On a resumed run, summarise what is already decided in two or three
lines and ask only what is still missing. Never re-ask an answered question.

## Interview rules

- One question at a time. Wait for the answer.
- Only mandatory questions: ones whose answer changes a file, a risk tier,
  or a gate. Target six to eight questions in total. If you need more, say
  why before you continue.
- Every question carries a proposed default, inferred from the repository
  or from the safest simple choice, so "yes" is a complete answer.
- Never ask what you can read from the repository or the conversation.
- "Skip", "you decide", or silence on an optional point means: use the
  default and record it as an assumption in the file it affects, with the
  human's name and the date. An assumption the human can see and correct
  beats a question they resent.
- Keep each question to one or two sentences. No preamble, no explaining
  the whole method. The human is busy; that is why this playbook exists.

## The questions

Adapt the wording, keep the order, skip any the repository already answers.

1. **Project and purpose.** "Project name is `<inferred>`, purpose:
   `<one sentence you drafted>`. Correct, or give me your one sentence?"
   Fills `README.md` and `CONTEXT.md`.
2. **Accountable humans.** "Who is the project owner, and who is the
   developer for the first change? If both are you, just say so."
   Owner and developer must be named humans. Never invent names. If the
   human will not name them yet, stop: initialization cannot finish
   honestly without accountable humans. Record what is done and say what
   is missing.
3. **Scope boundary.** "In scope: `<draft>`. Out of scope: `<draft>`.
   Anything to move across the line?" Fills `CONTEXT.md` and the protected
   areas in `AGENTS.md`. Ask about protected areas only if the repository
   suggests some, for example payments, authentication, or migrations.
4. **Data and dependencies.** "What data will this handle, and any external
   services or suppliers? Default if you skip: no personal or regulated
   data, no new supplier, recorded as an assumption to confirm."
   This drives data classification in `CONTEXT.md` and the security section
   of the first spec. If personal, sensitive, or regulated data appears,
   ask the follow-ups in [`../docs/compliance.md`](../docs/compliance.md)
   that apply, and only those. Do not claim any obligation applies or does
   not apply; record applicability as a question for the owner where it is
   unclear.
5. **Commands.** "Install, run, and test commands look like `<inferred>`.
   Correct?" Skip entirely if the repository proves them. Fills
   `AGENTS.md` and `README.md`. If there is no code yet, record the
   intended commands as an assumption.
6. **Constitution check.** "The constitution has ten principles. Default:
   keep them all. Any your team will not enforce, that I should delete
   now?" Also resolve the project-specific principle placeholder: propose
   one from the answers so far, or delete the line. A principle nobody
   enforces is worse than none.
7. **Security reporting and licence.** "Private vulnerability reporting
   route and licence: `<inferred from repo, or 'not decided yet'>`."
   Never invent a contact address or a licence decision. If undecided,
   write that plainly in `SECURITY.md` or `README.md` as a pending
   decision with an owner, and list it in the final summary. Pending and
   honest beats filled in and false.
8. **First change.** "What is the first significant change you want to
   build? One or two sentences. I will draft the spec and propose a risk
   tier." This is the input to the first spec below.

Questions 2 and 8 are never skippable. Everything else has a default.

## Write the files

As answers land, write them into the files. Do not batch everything to the
end: if the session is interrupted, the files are the resumable state.

- `README.md`: name, purpose, quick start commands, owner, licence or
  pending decision.
- `AGENTS.md`: commands, scope boundary, protected areas.
- `CONSTITUTION.md`: principles kept, deleted, or added, per question 6.
- `CONTEXT.md`: purpose, users, boundary, data table, dependencies with
  exit paths, glossary terms the human actually used.
- `SECURITY.md`: real reporting route, or an explicit pending decision.
- `SPECTRAIL_VERSION`: record the SpecTrail version and, if the human can
  tell you, the origin commit copied from. If unknown, say unknown; never
  invent a commit hash.
- `CHANGELOG.md`: keep the starting entry truthful.

Replace every placeholder you can. Any placeholder that remains must be a
deliberate pending decision, named in your final summary with an owner.
Never leave a placeholder by accident, and never fill one with an invented
name, contact, policy, or legal conclusion.

## Draft the first spec

From the answer to question 8, copy
[`../docs/specs/_template.md`](../docs/specs/_template.md) to
`docs/specs/0001-<short-name>.md` and draft it:

- Status `draft`. Owner and developer from question 2. Approver `TBD`
  until a named human approves.
- Propose the risk tier from [`../docs/workflow.md`](../docs/workflow.md)
  and say why in one line. When in doubt between tiers, propose the higher
  one and let the human argue it down.
- Testable acceptance criteria, scope and out of scope, security and
  compliance impact proportionate to the tier, smallest design,
  alternatives including do nothing, tasks linked to requirements,
  verification, rollout and rollback.
- Record every default the human skipped under "Assumptions and
  decisions", with who can overturn it.
- If a hard-to-reverse decision surfaced, draft an ADR from
  [`../docs/adr/0000-template.md`](../docs/adr/0000-template.md) with
  status `proposed`. An ADR is proposed by you and accepted only by a
  named human.
- Keep it to one or two pages. If it grows, propose splitting the change
  into vertical slices instead of writing more.

Run the validator and fix what it reports:

```bash
python3 tools/validate_specs.py
```

## Stop at the gate

Initialization ends at the approval gate, not at code. Summarise:

- files filled in, and any placeholder left as a pending decision, with
  owner;
- assumptions recorded from skipped questions;
- the draft spec path, proposed risk tier, and what approval means;
- who must approve: a named human, and for high risk someone other than
  owner and developer.

Then ask the human to read the spec and approve, reject, or request
changes. Approval is recorded by the approver's name, the date, and the
spec status changing to `approved`, after they have read it. Only then may
implementation start, normally by running
[`new-feature.md`](new-feature.md) against the approved spec, in the same
session if the human says so.

## You must not

- Approve the spec, the ADR, or your own work, or record an approval the
  human did not explicitly give after reading the material.
- Invent owners, approvers, contacts, licence decisions, policies, or
  compliance conclusions.
- Start writing implementation code before the gate for the risk tier has
  passed. Scaffolding the human explicitly asked for as the first change
  is implementation; it goes through the spec like anything else.
- Ask a question the repository already answers, or turn the interview
  into a form. If the human gets bored, you are doing it wrong: shorten.
- Commit secrets, personal data, or production data, or paste them into
  any file.

## If something goes wrong

- Human stops mid-interview: leave files as they are, summarise what is
  decided and what is missing, and say re-running this playbook resumes
  from the files.
- Answers contradict the repository: trust the human, note the
  contradiction in the summary, and update the files to match the human.
- Validator fails on your draft: fix the draft, not the validator. If the
  failure is a genuine template defect, say so plainly and record it as an
  open question instead of working around it silently.
