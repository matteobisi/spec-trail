# {{PROJECT_NAME}}

{{ONE_SENTENCE_PURPOSE}}

## Quick start

```bash
{{INSTALL_COMMAND}}
{{RUN_COMMAND}}
{{TEST_COMMAND}}
```

## First setup

Tell any coding agent: "Follow `prompts/01-project-initialization.md` and guide me." It asks a few short questions, fills in the foundational files, drafts the first spec, and stops for human approval. For each later significant change, say: "Follow `prompts/new-feature.md`." No slash-command system is required; see [`prompts/README.md`](prompts/README.md).

## How we work

This project uses a lightweight spec-driven workflow:

- Low-risk change: issue plus pull or merge request.
- Medium-risk change: one short spec in `docs/specs/`, approved by a named human before implementation.
- High-risk change: spec, security and risk analysis, ADR when needed, independent approval, verification, and rollback plan.

Read:

- [`AGENTS.md`](AGENTS.md) for coding-agent instructions.
- [`CONSTITUTION.md`](CONSTITUTION.md) for project principles.
- [`CONTEXT.md`](CONTEXT.md) for domain and system boundary.
- [`docs/workflow.md`](docs/workflow.md) for risk tiers, gates, and roles.
- [`docs/compliance.md`](docs/compliance.md) for EU regulatory references and applicability limits.
- [`docs/specs/README.md`](docs/specs/README.md) before writing a spec.
- [`docs/adr/README.md`](docs/adr/README.md) before recording a hard-to-reverse decision.
- [`prompts/`](prompts/) for the guided initialization and new-feature playbooks.
- [`SPECTRAIL_VERSION`](SPECTRAIL_VERSION) for the SpecTrail origin of this template. Record the commit or tag you copied from.
- [`CHANGELOG.md`](CHANGELOG.md) for notable changes.

Validate specs with the included validator, from any directory:

```bash
python3 tools/validate_specs.py
```

CI examples live in `examples/ci/`. Copy the GitHub Actions example to `.github/workflows/validate.yml` or the GitLab job into `.gitlab-ci.yml` to activate CI; the examples explain the permissions that copy can require.

## Owners

- Project owner: {{PROJECT_OWNER}}
- Security contact route: see [`SECURITY.md`](SECURITY.md)

## Licence

{{LICENCE_DECISION}}
