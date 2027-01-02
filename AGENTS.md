# AGENTS.md

Operational instructions for any coding agent working in this repository.

## Read first

1. [`CONSTITUTION.md`](CONSTITUTION.md)
2. [`CONTEXT.md`](CONTEXT.md)
3. [`docs/workflow.md`](docs/workflow.md)
4. The relevant spec in `docs/specs/` or `examples/`, and any linked ADR

## Guided playbooks

When a human asks you to initialize a project from the template, follow [`prompts/01-project-initialization.md`](prompts/01-project-initialization.md). When they ask for a new feature or significant change, follow [`prompts/new-feature.md`](prompts/new-feature.md). The playbooks are plain Markdown for any agent; a tool-specific command mapped to one of them means that playbook and nothing more. Interview briefly, record skipped answers as assumptions, and stop at the human approval gate.

## Rules

- A named human is accountable for every change. AI assistance must be disclosed in the spec or review request.
- Do not approve your own spec, code, or pull/merge request.
- Do not invent owners, approvers, contacts, policies, legal conclusions, or compliance claims.
- Keep changes small and reversible. Prefer vertical slices over broad rewrites.
- Do not add vendor-specific agent files or commands to the core. `AGENTS.md` is the neutral entry point.
- Do not add dependencies without recording why they are needed and what alternatives were considered.
- Never commit secrets, tokens, personal data, or production data.
- Update the spec, ADR, context, and changelog when a change makes them inaccurate.
- If a requirement is ambiguous and the choice affects security, data, cost, or irreversible design, stop and ask the named owner.

## Validation commands

Run these before handing work back:

```bash
python3 tools/validate_specs.py
python3 -m unittest discover -s tests -v
python3 -m unittest discover -s examples/pilot-cert-expiry/tests -v
```

Run the pilot on its sample inventory:

```bash
python3 examples/pilot-cert-expiry/cert_expiry_watch.py \
  examples/pilot-cert-expiry/sample-inventory.json \
  --today 2026-12-26 --days 45
```

The sample contains expiring certificates, so exit code `1` is expected for that command. Exit code `2` means invalid input or usage.

## Writing style

- English, simple and direct.
- Short documents that a human can review.
- No marketing claims.
- Do not use em dashes as separators. Use commas, colons, semicolons, parentheses, or separate sentences.
- State uncertainty plainly. Separate facts, assumptions, and decisions.
