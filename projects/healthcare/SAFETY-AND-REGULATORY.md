# Liberu Health — Clinical Safety, Security and Regulatory Assurance

## Assurance principle
Healthcare software can affect diagnosis, treatment, medication, referral, admission and discharge. Clinical safety is a design, delivery and operational responsibility. Passing tests is not proof of clinical safety. Intended purpose, users, environment, hazards, residual risks, training, configuration and operating procedures all matter.

## UK-first regulatory workstream
Maintain a jurisdictional applicability register and obtain specialist advice for each product and deployment. Assess as applicable:
- UK GDPR and Data Protection Act 2018, including special-category health data, lawful basis, Article 9 condition, transparency, controller/processor responsibilities, DPIAs, rights, retention and international transfers.
- NHS DSPT and applicable NHS information governance/security requirements.
- NHS Digital Technology Assessment Criteria where procurement or NHS deployment requires it.
- DCB0129 clinical risk management in manufacture and DCB0160 clinical risk management in deployment/use, where applicable. Manufacturer and deploying-organisation responsibilities are distinct and must be coordinated.
- CQC, GPhC and other professional/service regulation as applicable.
- MHRA medical-device software rules where intended purpose/function may constitute a medical device; assess each product/feature rather than the platform name.
- GMP, GDP and GVP for relevant pharmaceutical manufacturing, distribution and pharmacovigilance.
- NHS/national interoperability, terminology, identity and cyber-security standards relevant to each integration.

Never claim NHS compliance, DTAC approval, DSPT certification, MHRA approval or DCB compliance unless the exact scope, evidence and approval status justify the claim.

## Clinical safety management system
Appoint a suitably qualified Clinical Safety Officer (CSO) with release-blocking authority. Maintain clinical safety policy and plan; intended-purpose statement and system boundary; hazard log and risk assessment; safety requirements linked to design and verification; clinical safety case/report where required; supplier/integration assessments; change/release assessment; incident/near-miss process; post-deployment monitoring; training and customer deployment guidance.

Trace each hazard to safety requirement, design control, verification evidence and residual-risk acceptance.

## High-risk workflow controls
- Patient matching: no unsafe automatic merge; distinguishing identifiers and governed duplicate resolution.
- Wrong patient: persistent identity banner, encounter context confirmation and revalidation at high-risk actions.
- Medication: separate request, authorisation, dispense, administration and patient statement; preserve dose units/route; display warnings with provenance and override reason.
- Results: clinically governed critical thresholds; track acknowledgement, escalation, recipient and response.
- Signing: show patient, encounter, author and content; amend signed records through auditable correction.
- Referral/discharge: track destination, transmission acknowledgement, receipt, ownership and outstanding actions.
- Break-glass: explicit reason, bounded scope/time, immediate audit and retrospective review.
- Downtime: documented manual fallback, reconciliation and safe recovery; never silently queue safety-critical actions for later.

## Privacy and information governance
Complete a DPIA before real patient data processing. Map controller/processor roles, purposes, lawful bases, data flows, recipients, retention, subprocessors and transfers. Consent is not the universal lawful basis for care processing; model consent, legal basis, confidentiality, preferences and disclosure separately.

Apply minimisation, purpose limitation, retention schedules, access/export, correction/erasure workflows, legal holds, pseudonymisation and secure disposal. Synthetic data is default in development/test. Production data must not enter non-production without documented approval and safeguards.

## Security engineering
Threat-model trust boundaries. Require workforce MFA, secure sessions, least privilege, RBAC+ABAC, tenant isolation, encryption, managed keys, secret rotation, vulnerability management, dependency/SBOM scanning, signed releases, protected backups, restore tests, incident response and independent penetration testing. Audit access, export, disclosure, mutation, break-glass, identity merge, signature, prescribing, dispense, result release and configuration. Audit must be tamper-evident and access-controlled without becoming an uncontrolled PHI store.

## AI and clinical decision support
AI is disabled by default for clinical decision-making until intended purpose and assurance are approved. AI-assisted documentation/summarisation must identify generated content, preserve source references, require clinician review before entering the record, record model/version/reviewer, protect data from provider reuse and support correction. No automated diagnosis, triage, prescribing, result interpretation or treatment recommendation without separate safety, performance, bias, explainability and regulatory assessment.

## Validation and release gates
Each release needs product-owner, engineering, security, privacy, clinical safety, integration and operational readiness approval. Pharma scope adds quality assurance and validated-system lifecycle evidence. Include negative tests, usability/human factors, downtime/recovery drills, migration reconciliation, backup restore, audit review and customer training.

## International expansion
Keep jurisdictional rules in versioned policy/configuration packs with effective dates and legal owner. Each country launch requires local privacy, medical-device, professional practice, prescribing, controlled-drug, reimbursement, data residency, terminology, interoperability and language review.
