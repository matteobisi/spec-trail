# Compliance evidence mapping

SpecTrail is designed to produce development evidence that can support European regulatory obligations. It does not make a project, product, or organisation compliant by itself.

Applicability depends on the entity, product, customer, contract, and Member State law. Confirm scope with legal, compliance, and security stakeholders. This document is engineering guidance, not legal advice.

## Reference model

SpecTrail's normative references are European Union law: NIS2, DORA with its regulatory technical standards, and the Cyber Resilience Act, with GDPR and AI Act prompts where they touch a spec. Practice frameworks, secure development standards, and maturity models may inform a team's own policies, but they are not SpecTrail's normative foundation and are not cited here as EU requirements. The method itself is usable anywhere; only the regulatory references are European.

## Principles

- Record who decided, who built, who approved, and what evidence was checked.
- Assess security and data impact during specification and design, not after release.
- Keep supplier and dependency changes visible.
- Make changes testable, reviewable, reversible, and traceable to a release.
- Keep vulnerability handling and support responsibilities explicit.
- Retain records according to organisational policy and applicable law. This template does not set a retention period.

## Applicability first

Do not assume every act applies to every organisation or project.

| Act | Who it binds | Limit SpecTrail must state |
| --- | --- | --- |
| DORA, Regulation (EU) 2022/2554 | Financial entities listed in Article 2(1)(a) to (t). ICT third-party service providers are in Article 2(1)(u), reached mainly through financial entities' contracts and, for critical providers, EU oversight. Applies since 17 January 2025, proportionality in Article 4. | A software supplier is usually not directly a DORA financial entity. SpecTrail evidence supports the customer's change control and third-party duties; it is not the register of information, incident reporting, or resilience testing. |
| Delegated Regulation (EU) 2024/1774 | The same financial entities, as regulatory technical standards supplementing DORA's ICT risk management framework. | Only Articles 16 and 17 are cited here, because they touch development and change. The rest is organisational policy detail a template should not restate. |
| NIS2, Directive (EU) 2022/2555 | Essential and important entities in Annex I and II sectors, generally at least medium-sized (Article 2(1)), with size-independent cases in Article 2(2) to (4); classification in Article 3. It is a directive: obligations bite through national transposition. | Whether a given company is in scope is a national-law and size question SpecTrail cannot answer. Article 21 measures are outcomes, not a control catalogue. |
| Implementing Regulation (EU) 2024/2690 | Only the eleven relevant entity types in Article 1, including cloud, data centre, managed service and managed security service providers, and only where NIS2 itself applies. | Most NIS2 entities are not under 2024/2690. Its Annex section 6 is a useful engineering reference for others, but must not be presented as binding on everyone. |
| CRA, Regulation (EU) 2024/2847 | Products with digital elements made available on the EU market whose intended or foreseeable use includes a data connection to a device or network (Article 2(1)), with sectoral exclusions. Duties fall mainly on manufacturers, then importers and distributors. | Internal tools and pure services need separate analysis. SpecTrail does not classify products, run conformity assessment, or issue declarations. |
| AI Act, Regulation (EU) 2024/1689 | Providers placing AI systems or general-purpose AI models on the Union market and deployers established or located in the Union, plus importers, distributors, and others (Article 2(1)). | Note only, no mapping. See the AI Act prompt below. |
| GDPR, Regulation (EU) 2016/679 | Controllers and processors of personal data. | Prompt only, not a foundation. See the GDPR prompt below. |

## NIS2

Directive (EU) 2022/2555 requires essential and important entities to take appropriate and proportionate cybersecurity risk-management measures. Article 21(2) includes, among other measures:

- supply-chain security, including security aspects of relationships with direct suppliers and service providers (Article 21(2)(d));
- security in network and information systems acquisition, development, and maintenance, including vulnerability handling and disclosure (Article 21(2)(e));
- access control and asset management;
- incident handling, business continuity, and effectiveness assessment.

For the eleven provider types it binds, Commission Implementing Regulation (EU) 2024/2690 sets more detailed technical and methodological requirements. Annex section 6 covers security in acquisition, development, and maintenance, including secure development life cycle, configuration management, change management, security testing, patch management, and vulnerability handling and disclosure.

SpecTrail supports that evidence model with named owner, developer, and approver; risk tier and security impact in each significant spec; dependency and supplier changes recorded before implementation; ADR for hard-to-reverse architecture and supplier choices; test and verification evidence linked to requirements; rollout, rollback, and residual risk records; and private vulnerability reporting guidance in `SECURITY.md`.

It does not replace an information security management system, asset inventory, incident process, supplier contracts, access reviews, backups, or management approval of risk measures.

## DORA

Regulation (EU) 2022/2554 binds financial entities directly. ICT third-party service providers that support them are reached mainly through contractual requirements and, for critical providers, EU oversight. For a supplier team, SpecTrail is evidence support for the customer's obligations, not a direct DORA programme.

Two areas are most relevant to a development template:

1. **ICT risk and change management.** DORA Article 9(4)(e) requires documented policies, procedures, and controls for ICT change management so that changes are recorded, tested, assessed, approved, implemented, and verified in a controlled manner. Delegated Regulation (EU) 2024/1774 adds detail: Article 16 covers acquisition, development, and maintenance of ICT systems, including testing and approval before use, source code review covering static and dynamic testing, and analysis of third-party and open-source code before production; Article 17 covers the change management procedure, including verification that security requirements are met, independence of approving functions from requesting and implementing functions, documented purpose, scope, timeline, and expected outcomes, and fall-back or abort procedures.
2. **ICT third-party risk.** DORA Article 28 requires financial entities to manage ICT third-party risk and maintain a register of information on contractual arrangements. Article 30 sets required contractual provisions, with stronger expectations where services support critical or important functions.

SpecTrail helps a supplier or internal team show what changed and why; who owned, built, reviewed, and approved it; which dependencies, subprocessors, or ICT services were introduced; how the change was tested and verified; how it can be rolled back or exited; and which residual risks remain and who accepted them.

SpecTrail does not maintain the DORA register of information, assess concentration risk, negotiate contract terms, classify critical or important functions, or report incidents to supervisors. Those remain organisational processes. The spec should link to the relevant register entry, contract, or risk assessment where one exists.

## Cyber Resilience Act

Regulation (EU) 2024/2847 applies to products with digital elements made available on the EU market, subject to scope and exclusions.

Key dates:

- **11 September 2026:** reporting obligations for actively exploited vulnerabilities and severe incidents apply (Article 14).
- **11 December 2027:** the main obligations apply, including essential cybersecurity requirements, vulnerability handling, technical documentation, conformity assessment, and related manufacturer duties (Article 71(2)).

For products in scope, SpecTrail can support the engineering record behind security by design and secure default configuration decisions; risk assessment inputs for technical documentation; component and dependency inventory, including SBOM generation in the release process; vulnerability handling, coordinated disclosure, and security update planning; support period decisions and end-of-support communication; test evidence and known residual risk; and traceability from product requirement to release.

SpecTrail does not determine whether a product is in scope, classify it under the CRA annexes, perform conformity assessment, create an EU declaration of conformity, or submit reports. Those decisions need product, legal, and compliance review.

Internal tools and services need separate analysis. Do not assume that every internal project is a CRA product, and do not assume that a customer-facing product is out of scope.

## AI Act prompt

Regulation (EU) 2024/1689 binds providers and deployers of AI systems in the roles listed in Article 2(1). SpecTrail does not map it. Using a coding agent does not by itself make a team an AI provider, and SpecTrail does not classify AI systems or replace provider or deployer obligations. What the spec should record is AI assistance, any AI system, model, or agent permission the change introduces or modifies, and who classified it. Classification is a legal and product decision, not a template field.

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

| Regulatory requirement | SpecTrail control | Expected evidence | Applicability limit |
| --- | --- | --- | --- |
| Risk-based change management: DORA Art. 9(4)(e); 2024/1774 Art. 17 | Risk tier in spec, gates proportional to tier | Spec with tier rationale, approval record, release record | Binds financial entities; suppliers support it contractually |
| Separation of responsibilities: 2024/1774 Art. 17(1)(b) | Approver independent for high risk; agent never approves | Named owner, developer, approver in spec and review | Independence is of functions; small teams record how they approximate it |
| Requirements and security requirements before build: NIS2 Art. 21(2)(e); 2024/2690 Annex 6.2; CRA Annex I | Spec scope, acceptance criteria, security impact section | Approved spec before implementation | 2024/2690 binds eleven provider types only; CRA binds products, not every project |
| Secure development and code review: 2024/1774 Art. 16; 2024/2690 Annex 6.2 | Verification section, review request checks, AI disclosure | Test and scan results linked to requirements | Depth is risk-based; template sets no tooling mandate |
| Testing and verification before production: 2024/1774 Art. 16; DORA Art. 9(4)(e) | Definition of done, evidence links | Test reports, approval before release | Criticality decides depth; SpecTrail records, it does not test |
| Supply chain and third-party risk: NIS2 Art. 21(2)(d); DORA Arts. 28, 30; CRA component duties | Dependency and supplier list in spec, ADR for hard-to-reverse choices | Supplier and dependency record, exit path | Register of information and contracts stay organisational |
| Vulnerability handling and disclosure: NIS2 Art. 21(2)(e); CRA Art. 14 and Annex I | `SECURITY.md` route, spec vulnerability questions | Disclosure process link, triage and fix records | CRA reporting duties and timelines are the manufacturer's, not the template's |
| Traceability and evidence preservation: DORA Arts. 6, 9; NIS2 Art. 21; CRA technical documentation | Requirement to task to test to review to release chain in Git | Linked spec, ADR, review, release note, residual risk | Retention periods are set by law and policy, not by SpecTrail |
| Rollback and recovery: DORA Art. 11; 2024/1774 Art. 17(1)(e); NIS2 Art. 21(2)(c) | Rollout and rollback section in every spec | Rollback plan, rehearsal or test note | Business continuity programme stays organisational |

The validator in CI supports evidence quality by checking accountable humans and approval fields. It is not a legal control by itself.

## Questions for each regulated change

Add answers or links in the spec when relevant:

1. Which obligation, customer requirement, or internal policy drives this change?
2. Does it affect a critical or important function, an essential service, or a product with digital elements?
3. What data is processed, where, and by which suppliers?
4. What new dependency, subprocessor, model, or external service is introduced?
5. Does this change introduce or modify an AI system, model, or agent permission, and who classified it?
6. What is the exit path if the supplier or component must be replaced?
7. What security testing is proportionate to the risk?
8. How are vulnerabilities in this component received, triaged, fixed, and disclosed?
9. What support period applies, and who owns end-of-life?
10. What evidence must be retained, where, and for how long?
11. Who accepted the residual risk?

If the answer is unknown, write that plainly and assign an owner and date to resolve it. An honest open question is better evidence than a confident guess.
