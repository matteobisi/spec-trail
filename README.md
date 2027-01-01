# SpecTrail

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Contributors](https://img.shields.io/github/contributors/matteobisi/spec-trail)](https://github.com/matteobisi/spec-trail/graphs/contributors)

[![Project Status: Early](https://img.shields.io/badge/Project%20Status-Early-blue.svg)](#status-and-licence)

> European engineering governance for AI-assisted software development.

SpecTrail is a lightweight, vendor-neutral template for spec-driven development in European regulated environments. It connects engineering specifications, security and risk decisions, named human accountability, controlled changes, verification, and traceable delivery evidence, in Git and Markdown, independent of any AI vendor, IDE, coding agent, or hosting platform.

Its regulatory references are European Union law. SpecTrail helps teams produce the engineering evidence those obligations call for. It does not make a project, product, or organisation compliant, and it does not replace legal, risk, or security review.

It is not another framework and it does not require a specific AI agent, IDE, hosting platform, or slash-command system. The core is Git, Markdown, named human accountability, and evidence that a reviewer can actually read.

## The problem

Many spec-driven workflows generate more documents than anyone reviews. The result looks disciplined, but the important decisions are buried in generated text and nobody can say who approved what.

SpecTrail takes the opposite approach:

- few artifacts, with an explicit human reading budget;
- one short spec for each significant change;
- process proportional to risk;
- real human approval gates;
- traceability from requirement to release evidence;
- no dependency on one AI vendor or code-hosting platform.

The traceability chain is:

```text
requirement -> risk/decision -> task -> test -> PR/MR approval -> release -> evidence
```

## Who it is for

- Teams starting a new project who want a small, durable way of working.
- Teams using coding agents and wanting human control without heavy ceremony.
- Organisations that need development evidence for obligations such as NIS2, DORA, or the Cyber Resilience Act, or that use AI coding agents under European rules.
- Existing projects that want to adopt the practice incrementally, starting with the next bounded change.

## Who it is not for

- Teams looking for a complete project-management system, a compliance management system, or a policy engine.
- Projects that need formal requirements engineering for safety-critical certification.
- Anyone expecting a template, by itself, to make a product or organisation compliant with a regulation.

SpecTrail helps produce evidence. It does not replace legal review, risk management, secure development controls, testing, or operational processes.

## Quick start in 15 minutes

1. Copy the [`template/`](template/) directory into a new repository. It is self-contained: foundational files, workflow and compliance guidance, spec and ADR templates, the validator in `tools/`, review templates, CI examples, and `CHANGELOG.md`. Nothing else needs copying.
2. Record the commit or tag you copied from in `SPECTRAIL_VERSION`, so later updates can be diffed against upstream.
3. Replace every `{{PLACEHOLDER}}` in `README.md`, `AGENTS.md`, `CONSTITUTION.md`, `CONTEXT.md`, and `SECURITY.md`.
4. Keep the constitution to one page. Delete principles your team will not enforce.
5. Fill in `CONTEXT.md` with the system boundary, users, data, and external dependencies.
6. For the first significant change, copy `docs/specs/_template.md` to `docs/specs/0001-short-name.md`.
7. Name the owner and developer. Get a human approver before implementation when the risk tier requires it.
8. Validate the specs:

   ```bash
   python3 tools/validate_specs.py
   ```

   With no arguments the validator checks `docs/specs` and `examples` under the project root that contains `tools/validate_specs.py`, each only when it exists, so it works in a copied template project and from any directory, including a project nested in a monorepo. Pass explicit paths to validate somewhere else; explicit paths resolve from the current directory. A fresh copy with no specs yet passes with zero spec files.

9. Optionally install CI from `examples/ci/`: copy the GitHub Actions example to `.github/workflows/validate.yml`, or the GitLab job into `.gitlab-ci.yml`. The examples explain the permissions that copy can require. Until the file is in place, CI is not active.

For an existing codebase, read [Adopting SpecTrail in existing projects](docs/adopting-in-existing-projects.md). Do not reconstruct the history of the whole system. Start with the next change.

## Risk tiers

| Risk | Typical change | Minimum process |
| --- | --- | --- |
| Low | Documentation, small bug fix, refactoring with no behaviour change | Issue plus pull request or merge request |
| Medium | New feature, new integration, behaviour change with limited blast radius | One short spec, approved by a named human before implementation |
| High | Authentication, sensitive data, infrastructure, supply chain, regulated function, irreversible decision | Spec, security and risk analysis, ADR when the decision is hard to reverse, verification and rollback plan, second reviewer |

A normal spec should fit in one or two pages. If it is much longer, split the change into vertical slices or explain why the risk justifies the extra reading.

## Repository map

| Path | Purpose |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | Short operational instructions for any coding agent |
| [`CONSTITUTION.md`](CONSTITUTION.md) | Ten testable project principles |
| [`CONTEXT.md`](CONTEXT.md) | Domain, system boundary, data, and dependency context |
| [`SECURITY.md`](SECURITY.md) | Private vulnerability reporting guidance |
| [`docs/workflow.md`](docs/workflow.md) | Workflow, gates, roles, and definition of ready and done |
| [`docs/compliance.md`](docs/compliance.md) | EU regulatory references, applicability limits, and evidence mapping (NIS2, DORA, CRA; GDPR and AI Act prompts) |
| [`docs/adopting-in-existing-projects.md`](docs/adopting-in-existing-projects.md) | Incremental brownfield adoption |
| [`docs/adr/`](docs/adr/) | Architecture Decision Records |
| [`docs/specs/`](docs/specs/) | Spec template and guidance |
| [`template/`](template/) | Copyable skeleton for a new project |
| [`tools/validate_specs.py`](tools/validate_specs.py) | Dependency-free spec validator |
| [`examples/pilot-cert-expiry/`](examples/pilot-cert-expiry/) | Small pilot project used to test the method |
| [`examples/ci/github-actions-validate.yml`](examples/ci/github-actions-validate.yml) | GitHub Actions CI example, actions pinned by SHA |
| [`examples/ci/gitlab-ci.yml`](examples/ci/gitlab-ci.yml) | GitLab CI example |
| [`tests/`](tests/) | Validator tests, template drift checks, and first-execution smoke test |

GitHub and GitLab review templates are included under `.github/` and `.gitlab/`. They are adapters around the same neutral core, not separate workflows.

## Pilot

[`examples/pilot-cert-expiry/`](examples/pilot-cert-expiry/) contains Cert Expiry Watch, a tiny Python command-line tool invented to test SpecTrail before showing it to a team. It includes a draft spec, implementation, sample data, and tests.

## Status and licence

Status: **early, v0.2, not yet released**. The project is public and open source, and the template is still being tried and refined, so expect changes.

SpecTrail is released under the [MIT Licence](LICENSE).

## Inspiration

SpecTrail is an original synthesis. It borrows ideas, not text or templates, from:

- GitHub Spec Kit: constitution, clarification before planning, separation of what and why from how, and convergence checks against the spec. See the [Spec Kit agentic SDD reference](https://github.github.io/spec-kit/reference/agentic-sdd.html).
- AWS Kiro: traceability from requirements to design and tasks.
- OpenSpec: the distinction between living specifications and proposed changes. See the [OpenSpec getting started guide](https://github.com/fission-ai/openspec/blob/HEAD/docs/getting-started.md).
- Matt Pocock and AI Hero: interviewing against project context and ADRs, maintaining a shared domain language, and slicing work vertically. See [AI Hero open source](https://www.aihero.dev/open-source).

The European compliance evidence model, risk tiers, reading budget, and vendor-neutral core are SpecTrail's own focus.
