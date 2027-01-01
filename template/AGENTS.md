# AGENTS.md

Operational instructions for any coding agent working on {{PROJECT_NAME}}.

## Read first

1. [`CONSTITUTION.md`](CONSTITUTION.md)
2. [`CONTEXT.md`](CONTEXT.md)
3. [`docs/workflow.md`](docs/workflow.md) and, for regulated changes, [`docs/compliance.md`](docs/compliance.md)
4. The relevant spec in `docs/specs/` and any linked ADR

## Commands

```bash
{{INSTALL_COMMAND}}
{{TEST_COMMAND}}
{{LINT_OR_TYPECHECK_COMMAND}}
python3 tools/validate_specs.py
```

## Rules

- A named human owner and developer are accountable for every significant change.
- Disclose AI assistance in the spec or review request.
- Do not approve your own spec, code, or pull/merge request.
- Keep changes small, reversible, and linked to requirements.
- Do not add dependencies, suppliers, data flows, or permissions without recording the decision.
- Never commit secrets, tokens, personal data, or production data.
- Update spec, context, ADR, and changelog when a change makes them inaccurate.
- Ask the named owner when ambiguity affects security, data, cost, or irreversible design.

## Project boundaries

- In scope: {{IN_SCOPE}}
- Out of scope: {{OUT_OF_SCOPE}}
- Do not touch without explicit approval: {{PROTECTED_AREAS}}
