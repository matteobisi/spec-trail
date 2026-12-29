# Changelog

All notable changes to SpecTrail will be documented here.

## Unreleased

### Changed

- v0.2 EU-first positioning (2026-12-29): README tagline "European engineering governance for AI-assisted software development" as subtitle, lightweight template identity kept first, explicit "not a compliance management system" scope line.
- `docs/compliance.md` restructured around an EU-only normative reference model and an applicability table before the mapping. Added references: Delegated Regulation (EU) 2024/1774 Articles 16 and 17 inside the DORA section, NIS2 Article 21(2)(e) cited explicitly, and a short AI Act (Regulation (EU) 2024/1689) applicability note with no mapping. GDPR kept as a spec-question prompt, not a foundation.
- Applicability limits clarified: DORA binds financial entities directly with ICT suppliers reached mainly contractually; NIS2 scope is sector plus size through national transposition; Implementing Regulation (EU) 2024/2690 binds only the eleven provider types in its Article 1.
- Evidence mapping replaced with a compact four-column table (regulatory requirement, SpecTrail control, expected evidence, applicability limit), nine rows.
- Spec template and workflow gained one applicability and AI prompt line each. Constitution, gates, validator, and tests unchanged.

### Added

- Initial v0.1 draft prepared on 2026-12-26. Not released yet.
- Vendor-neutral spec-driven development template with risk tiers and human approval gates.
- Workflow, compliance evidence mapping, and brownfield adoption guidance.
- Spec and ADR templates.
- Dependency-free Python spec validator with unit tests.
- Cert Expiry Watch pilot example with spec, CLI, sample data, and tests.
- GitHub and GitLab review templates and CI examples.

### Pending decisions

- Confirm the project name.
- Decide whether the repository stays private, is shared internally, or is released as open source.
- Choose a licence before any public release.
- Approve or revise ADR 0001 and the pilot spec.
