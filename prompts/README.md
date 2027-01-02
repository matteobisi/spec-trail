# Guided playbooks

SpecTrail ships two guided playbooks so a human does not have to drive the
process by hand, opening templates and guessing what to fill in first. The
coding agent interviews, drafts, and checks. The human answers short
questions, decides, and approves.

| Playbook | When | Result |
| --- | --- | --- |
| [`01-project-initialization.md`](01-project-initialization.md) | Once, right after copying `template/` into a new project and renaming it | Foundational files filled in, first spec drafted, stopped at the human approval gate |
| [`new-feature.md`](new-feature.md) | For each later significant change | Approved spec implemented with evidence, or a new spec drafted and stopped at the approval gate |

## How to invoke them

The playbooks are plain Markdown. They are the source of truth, and any
coding agent can run them. Say, in your own words:

```text
Follow prompts/01-project-initialization.md and guide me.
```

```text
Follow prompts/new-feature.md. I want to add <short description>.
```

No slash-command system is required. If your tool supports custom commands,
map a command to the playbook file in that tool's own configuration, for
example a command named `01-project-initialization` whose body says "Follow
`prompts/01-project-initialization.md`", and one named `new-feature` whose
body says "Follow `prompts/new-feature.md`". The mapping is a thin adapter
that lives outside the SpecTrail core. The playbook stays the same when you
change agent, IDE, or hosting platform, which is the point.

## Rules every playbook follows

- One question at a time, only questions that change the outcome, each with
  a proposed default so answering takes seconds. "Skip, you decide" is a
  valid answer and is recorded as an assumption, never silently.
- The agent never asks what it can read from the repository or the
  conversation.
- Six to eight questions is the target. If more are genuinely needed, the
  agent says why before continuing.
- The agent drafts and checks. A named human approves. The agent never
  approves its own spec or code, never invents an approver, and never
  starts implementation before the approval gate for the risk tier has
  passed.
- Work is resumable: answers, assumptions, and open questions are written
  into the project files as they are decided, so an interrupted session can
  be picked up by re-running the playbook. It first scans what is already
  filled in and asks only what is still missing.
- Prompts are not evidence. Specs, diffs, tests, reviews, and release
  records are evidence. See [`../docs/workflow.md`](../docs/workflow.md).
