# ADR 0001: Use Markdown and AGENTS.md as the neutral core

- Status: proposed
- Date: 2026-12-26
- Decision makers: Matteo Bisi, to confirm
- Related spec: none yet

## Context

Teams may use different coding agents, IDEs, and hosting platforms over the life of a project. If the development method is stored in vendor-specific files, prompts, or slash commands, changing tools can break the workflow and scatter the record of intent, approval, and evidence.

SpecTrail needs a durable core that humans can read without special tooling and that any coding agent can follow. It also needs thin adapters for platforms such as GitHub and GitLab without making either platform the source of truth.

## Decision

Use Git and Markdown as the neutral core.

- `README.md` explains the project to humans.
- `AGENTS.md` is the single neutral entry point for coding agents.
- `CONSTITUTION.md` records testable project principles.
- `CONTEXT.md` records domain language, system boundary, data, and dependencies.
- Specs and ADRs live as Markdown files in the repository.
- Platform review templates and CI files are adapters. They point back to the same spec, risk, approval, and evidence fields.
- Vendor-specific agent files, skills, hooks, and slash commands are not part of the core. A team may add them locally as adapters if they do not become the source of truth.

## Alternatives considered

### Adopt one existing spec-driven framework as the standard

Benefits: ready-made commands, templates, and community practice.

Drawbacks: workflow and artifacts follow another project's model; generated document volume can exceed the team's reading budget; migration cost rises if the framework or preferred agent changes.

### Use vendor-specific instruction files for each agent

Benefits: each tool gets instructions in its native place and format.

Drawbacks: rules drift between files, reviewers must check several sources, and the repository accumulates tool-specific ceremony.

### Keep process only in tickets and wiki pages

Benefits: familiar tools and no repository template to maintain.

Drawbacks: intent, code, tests, and approval evidence are separated; links rot; agents and new team members lack a stable in-repo context.

## Consequences

### Positive

- The method survives changes in AI vendor, IDE, and hosting platform.
- Reviewers can read the source of truth in the same review as the code.
- Small teams can start with no dependency beyond Git, Markdown, and Python for validation.
- GitHub and GitLab teams can share the same core process.

### Negative or accepted risk

- Markdown has no rich workflow enforcement. The validator checks structure, not judgement.
- Teams that want slash commands or agent skills must maintain those adapters themselves.
- `AGENTS.md` support varies by tool and version, so teams must verify that their chosen agent reads it or provide a thin adapter.

### Follow-up

- Matteo to approve, reject, or revise this ADR before v0.1 is shared.
- Test the core on the pilot example and one real team project before adding more artifacts.
