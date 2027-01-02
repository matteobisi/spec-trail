# Changelog

All notable changes to SpecTrail will be documented here.

## Unreleased

### Added in v0.3

- Guided playbooks (2027-01-02): `prompts/01-project-initialization.md` interviews the human after copying the template, fills in the foundational files, drafts the first spec, and stops at the human approval gate; `prompts/new-feature.md` implements an approved spec with evidence, or drafts a new spec from a short interview and stops at the gate. Plain Markdown for any agent, no slash-command system required; tool-specific command mappings are adapters outside the core. Interview rules cap questions at six to eight with proposed defaults, record skipped answers as assumptions, and resume from the files after interruption. Playbooks ship in `template/prompts/` as verbatim copies with drift checks, and the spec template gained an "Assumptions and decisions" section. Version bumped to early v0.3, still unreleased; no tag or release published.

### Fixed

- P0 first-execution fixes from a discarded Todo CLI pilot (issue #4): validator placeholder check is case-sensitive for `TODO` so "Todo" and CLI syntax such as `"<title>"` no longer block specs, and approved specs report every placeholder in one run; validator default paths work in a copied template project and nested layouts, with a clear error instead of a traceback; `template/` is now self-contained (workflow, compliance, validator, review templates, CI examples, `CHANGELOG.md`, `SPECTRAIL_VERSION` origin record) with drift checks against upstream copies; CI examples pin GitHub Actions by SHA with install instructions; a first-execution smoke test copies the template, fills minimal fields, and validates draft and approved specs with the default command.

### Added

- MIT licence (`LICENSE`, copyright Matteo Bisi) and public open-source release of the repository (2026-12-29), with README badge banner and private vulnerability reporting route in `SECURITY.md`.

### Changed

- v0.2 EU-first positioning (2026-12-29): README tagline "European engineering governance for AI-assisted software development" as subtitle, lightweight template identity kept first, explicit "not a compliance management system" scope line.
- `docs/compliance.md` restructured around an EU-only normative reference model and an applicability table before the mapping. Added references: Delegated Regulation (EU) 2024/1774 Articles 16 and 17 inside the DORA section, NIS2 Article 21(2)(e) cited explicitly, and a short AI Act (Regulation (EU) 2024/1689) applicability note with no mapping. GDPR kept as a spec-question prompt, not a foundation.
- Applicability limits clarified: DORA binds financial entities directly with ICT suppliers reached mainly contractually; NIS2 scope is sector plus size through national transposition; Implementing Regulation (EU) 2024/2690 binds only the eleven provider types in its Article 1.
- Evidence mapping replaced with a compact four-column table (regulatory requirement, SpecTrail control, expected evidence, applicability limit), nine rows.
- Spec template and workflow gained one applicability and AI prompt line each. Constitution, gates, validator, and tests unchanged.

### Added in the v0.1 draft

- Initial v0.1 draft prepared on 2026-12-26.
- Vendor-neutral spec-driven development template with risk tiers and human approval gates.
- Workflow, compliance evidence mapping, and brownfield adoption guidance.
- Spec and ADR templates.
- Dependency-free Python spec validator with unit tests.
- Cert Expiry Watch pilot example with spec, CLI, sample data, and tests.
- GitHub and GitLab review templates and CI examples.

### Pending decisions

- Confirm the project name.
- Approve or revise ADR 0001 and the pilot spec.
