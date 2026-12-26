# Context

This file gives humans and coding agents the shared language and system boundary for SpecTrail. Keep it factual and short. Update it when the project changes.

## Purpose

SpecTrail is a template and small validation toolset for spec-driven development. It helps a team record intent, risk, decisions, approval, and verification evidence without depending on a specific AI agent or hosting platform.

## Users

- Developers and team leads starting a new project.
- Reviewers who need to understand why a change is being made.
- Security, compliance, and audit stakeholders who need traceable development evidence.
- Coding agents that need stable project instructions and boundaries.

## In scope

- Markdown templates for specs, ADRs, context, and review requests.
- A risk-proportional workflow with human approval gates.
- A dependency-free validator for spec metadata and required sections.
- GitHub and GitLab adapters for review templates and CI.
- A small pilot example.

## Out of scope

- Project management, ticketing, or portfolio reporting.
- Legal advice or a compliance certification.
- A hosted service, database, or user account system.
- Agent-vendor-specific prompts, skills, hooks, or slash commands in the core.

## System boundary

```text
Developer or coding agent
        |
        v
Git repository: spec, ADR, code, tests, review evidence
        |
        v
CI validation -> human review -> release record
```

SpecTrail itself runs locally or in CI. It reads Markdown and JSON files from the repository. It does not need network access for validation or for the pilot example.

## Data

| Data | Classification | Notes |
| --- | --- | --- |
| Specs and ADRs | Internal by default | May contain architecture and risk information. Review before publishing. |
| Names of owner, developer, approver | Internal | Used for accountability. Use work identities agreed by the team. |
| Pilot certificate inventory | Synthetic sample data | Names and dates only. No keys, secrets, or real certificate material. |
| Vulnerability reports | Confidential | Handle through the private route in `SECURITY.md`. |

## External dependencies

| Dependency | Purpose | Exit path |
| --- | --- | --- |
| Git | Version control and review history | Any Git host or local repository |
| Markdown | Human-readable source of truth | Plain text, portable by design |
| Python 3 standard library | Validator and pilot CLI | Small scripts that can be ported or replaced |
| GitHub or GitLab | Optional review and CI adapters | Core workflow works without either |

## Glossary

| Term | Meaning |
| --- | --- |
| Spec | A short record of why a change is needed, what is in scope, how it will be verified, and who approved it |
| ADR | Architecture Decision Record for a significant, hard-to-reverse decision |
| Owner | Human accountable for the outcome and risk of a change |
| Developer | Human accountable for implementation, even when an agent helped write the code |
| Approver | Human who reviews and accepts the spec or change at a gate |
| Evidence | Linked tests, reviews, scans, approvals, and release records that show what happened |
| Vertical slice | A small change that delivers usable behaviour end to end |
