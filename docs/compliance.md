# Compliance evidence mapping

SpecTrail is designed to produce development evidence that can support European regulatory obligations. It does not make a project, product, or organisation compliant by itself.

Applicability depends on the entity, product, customer, contract, and Member State law. Confirm scope with legal, compliance, and security stakeholders. This document is engineering guidance, not legal advice.

## Principles

- Record who decided, who built, who approved, and what evidence was checked.
- Assess security and data impact during specification and design, not after release.
- Keep supplier and dependency changes visible.
- Make changes testable, reviewable, reversible, and traceable to a release.
- Keep vulnerability handling and support responsibilities explicit.
- Retain records according to organisational policy and applicable law. This template does not set a retention period.

## NIS2

Directive (EU) 2022/2555, known as NIS2, requires essential and important entities to take appropriate and proportionate cybersecurity risk-management measures. Article 21(2) includes, among other measures:

- supply-chain security, including security aspects of relationships with direct suppliers and service providers;
- security in network and information systems acquisition, development, and maintenance, including vulnerability handling and disclosure;
- access control and asset management;
- incident handling, business continuity, and effectiveness assessment.

For cloud computing service providers and certain other digital providers, Commission Implementing Regulation (EU) 2024/2690 sets more detailed technical and methodological requirements. Annex section 6 covers security in acquisition, development, and maintenance, including secure development life cycle, configuration management, change management, security testing, patch management, and vulnerability handling and disclosure.

SpecTrail supports that evidence model by requiring:

- named owner, developer, and approver;
- risk tier and security impact in each significant spec;
- dependency and supplier changes recorded before implementation;
- ADR for hard-to-reverse architecture and supplier choices;
- test and verification evidence linked to requirements;
- rollout, rollback, and residual risk records;
- private vulnerability reporting guidance in `SECURITY.md`.

It does not replace an information security management system, asset inventory, incident process, supplier contracts, access reviews, backups, or management approval of risk measures.

## DORA

Regulation (EU) 2022/2554, known as DORA, applies to financial entities and, through contractual and oversight mechanisms, to many ICT third-party service providers that support them.

Two areas are most relevant to a development template:

1. **ICT risk and change management.** DORA Article 9(4)(e) requires documented policies, procedures, and controls for ICT change management so that changes are recorded, tested, assessed, approved, implemented, and verified in a controlled manner.
2. **ICT third-party risk.** DORA Article 28 requires financial entities to manage ICT third-party risk and maintain a register of information on contractual arrangements. Article 30 sets required contractual provisions, with stronger expectations where services support critical or important functions.

SpecTrail helps a supplier or internal team show:

- what changed and why;
- who owned, built, reviewed, and approved it;
- which dependencies, subprocessors, or ICT services were introduced;
- how the change was tested and verified;
- how it can be rolled back or exited;
- which residual risks remain and who accepted them.

SpecTrail does not maintain the DORA register of information, assess concentration risk, negotiate contract terms, classify critical or important functions, or report incidents to supervisors. Those remain organisational processes. The spec should link to the relevant register entry, contract, or risk assessment where one exists.

## Cyber Resilience Act

Regulation (EU) 2024/2847, known as the Cyber Resilience Act or CRA, applies to products with digital elements made available on the EU market, subject to scope and exclusions.

Key dates:

- **11 September 2026:** reporting obligations for actively exploited vulnerabilities and severe incidents apply.
- **11 December 2027:** the main obligations apply, including essential cybersecurity requirements, vulnerability handling, technical documentation, conformity assessment, and related manufacturer duties.

For products in scope, SpecTrail can support the engineering record behind:

- security by design and secure default configuration decisions;
- risk assessment inputs for technical documentation;
- component and dependency inventory, including SBOM generation in the release process;
- vulnerability handling, coordinated disclosure, and security update planning;
- support period decisions and end-of-support communication;
- test evidence and known residual risk;
- traceability from product requirement to release.

SpecTrail does not determine whether a product is in scope, classify it under the CRA annexes, perform conformity assessment, create an EU declaration of conformity, or submit reports. Those decisions need product, legal, and compliance review.

Internal tools and services need separate analysis. Do not assume that every internal project is a CRA product, and do not assume that a customer-facing product is out of scope.

## GDPR prompt

The General Data Protection Regulation is not the focus of SpecTrail, but specs should prompt the right questions early:

- What personal data is processed, and for what purpose?
- What is the lawful basis, and who confirmed it?
- Is the data minimised, and how long is it retained?
- Who can access it, and how is access logged and reviewed?
- Are processors or subprocessors involved?
- Is a data protection impact assessment needed?
- How are data subject rights, deletion, and breach notification handled?

Record the answers or link the privacy assessment. Do not put personal data in the spec itself.

## Mapping

| SpecTrail practice or artifact | Evidence produced | Relevant obligations it can support |
| --- | --- | --- |
| Named owner, developer, approver | Accountability and segregation of duties | NIS2 governance and risk measures; DORA change control; CRA manufacturer responsibility |
| Risk tier and impact section | Risk assessment input and proportionality rationale | NIS2 Article 21; Implementing Regulation (EU) 2024/2690 Annex section 6; DORA ICT risk management; CRA risk assessment |
| Scope, non-scope, acceptance criteria | Controlled change definition and verification target | DORA Article 9(4)(e); NIS2 secure development; CRA technical documentation |
| ADR | Architecture, supplier, and exit decisions with alternatives | NIS2 supply-chain security; DORA third-party risk and exit planning; CRA security by design |
| Dependency and supplier list in spec | Component and supplier change record | NIS2 Article 21(2)(d); DORA Articles 28 and 30; CRA SBOM and vulnerability handling |
| Tasks linked to requirements | Traceability from intent to implementation | Secure development life cycle evidence across NIS2, DORA, and CRA |
| Tests and verification section | Security and functional test evidence | Implementing Regulation (EU) 2024/2690 security testing; DORA controlled change; CRA essential requirements |
| Pull or merge request approval | Independent human review record | NIS2 development and change controls; DORA approval and verification |
| Rollout and rollback plan | Controlled implementation and recovery evidence | NIS2 business continuity and change management; DORA resilience and change control |
| `SECURITY.md` and vulnerability process link | Coordinated disclosure and handling route | NIS2 vulnerability handling; CRA reporting and disclosure duties |
| Release record linked to spec | Version, date, evidence, residual risk | Audit trail for NIS2, DORA, and CRA technical documentation |
| Validator in CI | Consistent metadata and approval fields | Evidence quality control. It is not a legal control by itself. |

## Questions for each regulated change

Add answers or links in the spec when relevant:

1. Which obligation, customer requirement, or internal policy drives this change?
2. Does it affect a critical or important function, an essential service, or a product with digital elements?
3. What data is processed, where, and by which suppliers?
4. What new dependency, subprocessor, model, or external service is introduced?
5. What is the exit path if the supplier or component must be replaced?
6. What security testing is proportionate to the risk?
7. How are vulnerabilities in this component received, triaged, fixed, and disclosed?
8. What support period applies, and who owns end-of-life?
9. What evidence must be retained, where, and for how long?
10. Who accepted the residual risk?

If the answer is unknown, write that plainly and assign an owner and date to resolve it. An honest open question is better evidence than a confident guess.
