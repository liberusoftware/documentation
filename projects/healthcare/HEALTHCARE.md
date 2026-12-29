# Liberu Health — Product and Functional Scope

## Purpose
Build a reusable, modular healthcare and pharmaceutical platform for providers, hospitals, independent clinics, doctors, patients, pharmacies, laboratories and pharmaceutical manufacturers/distributors. Use a shared data and governance foundation while allowing product experiences to be deployed independently.

The first delivery is **Liberu Clinical**, initially for private clinics and independent practices. Hospital, pharmacy, laboratory and pharmaceutical capabilities are staged products, not assumptions that the first release contains every capability.

## Product principles
- Patient safety, privacy, security, accessibility and clinical governance are release requirements.
- Keep patient identity separate from login identity, practitioner identity, organisation identity and workforce employment.
- Record clinical facts with author, time, source, context, status, version, correction history and provenance.
- Distinguish medication request/prescription from authorisation, dispensing, administration and patient-reported use.
- Keep domain ownership independent of presentation framework and deployment topology.
- Provide auditable, permission-aware access, including time-limited emergency break-glass access with retrospective review.
- Prefer open standards and documented, versioned APIs; do not embed external integration assumptions in domain logic.
- Support tenant isolation and customer-specific hosting without weakening shared security controls.
- Do not claim regulatory compliance or clinical safety until evidence and approvals exist.

## Actors
Patients and representatives; doctors and registered clinicians; nurses and allied health professionals; pharmacists and technicians; laboratory scientists and phlebotomists; hospital administrators; clinical coders; medical records and information-governance teams; pharmaceutical quality and regulatory teams; procurement, finance and operations teams; system administrators; integration operators; auditors.

Authorization combines organisation, site, care relationship, purpose, resource sensitivity, workforce registration, assigned duties, patient consent and applicable legal basis. Avoid a single global role list as the only access control.

## Product boundaries

### Liberu Clinical — first product
Patient registration and identity matching; practitioner directory and registration references; appointment scheduling and attendance; encounter lifecycle; consultation notes; diagnoses and problems; observations and vital signs; allergies and adverse reactions; medication history and reconciliation; prescription requests; investigation orders and results; referrals; care plans; clinical documents; consent and disclosure; clinical audit; patient and clinician workspaces.

Initial MVP is a bounded outpatient journey: safely register or match a patient; book and check in; conduct a consultation; create a signed/versioned note; record diagnosis and observations; create medication or investigation requests where enabled; arrange follow-up; provide an auditable patient summary.

### Liberu Hospital
Patient administration, admission/discharge/transfer, wards, beds, capacity, transfers, emergency department, theatre scheduling, perioperative workflows, nursing observations, medication administration, discharge planning, referrals and operational views. High-acuity workflows require separate hazard analysis and assurance.

### Liberu Pharmacy
Prescription intake, patient/prescriber verification, clinical/legal screening, interaction and allergy checks, dispensing, product selection, substitution policy, stock and batch traceability, controlled-drug registers and reconciliation, cold chain, patient counselling and jurisdiction-specific claims interfaces.

### Liberu Pharma
Medicinal product master data, substances and formulations, manufacturing orders, materials, suppliers, equipment, batch/lot genealogy, in-process controls, deviations, CAPA, change control, validation, quality release, stability, regulatory submissions, pharmacovigilance, safety signals, recalls, distribution, serialisation and cold-chain controls.

### Liberu Laboratory
Order intake, priority, specimen collection and chain of custody, accessioning, worklists, instruments, analytical workflows, quality control, result validation, critical-result escalation, amended results and report distribution. Model units, reference ranges, methods and provenance explicitly.

### Liberu Patient and Liberu Doctor
Independently deployable experience layers over approved APIs. They must not duplicate clinical domain rules or bypass server-side authorization. Patient access depends on identity assurance, representation, consent, record-release policy and law.

### Liberu Health ERP
Finance, procurement, workforce, rota interfaces, assets, facilities, inventory, contracts, service management, costing, governance, audit and reporting. Reuse existing Liberu enterprise capabilities through public contracts where suitable.

## Shared healthcare capabilities
Identity resolution; patient and practitioner registries; organisation/site/location hierarchy; consent and legal-basis records; terminology and code-system management; clinical documents; workflow and task orchestration; notifications; audit and provenance; access review; API gateway and interoperability; data quality; reporting; migration; configuration; entitlement; localization; deployment and observability.

## Clinical record semantics
Every record defines a stable identifier and patient subject; clinical effective time and system-recorded time; author, recorder, responsible practitioner and source; encounter, organisation, location and care context; status, verification and signature state; version, amendment reason, supersession relationship and retention category; terminology coding plus display and coding-system version; and data-quality/provenance markers.

Corrections preserve the original record and audit trail. Signed records are not silently overwritten. Deletion is exceptional and governed by retention, correction, erasure and clinical record policies.

## Medication lifecycle
Represent separately medication catalogue/product; medication request/prescription; prescribing decision and authorisation; dispense event and supplied quantity; administration event; medication statement/history; reconciliation; allergy/interaction alert; discontinuation/cancellation. Capture prescriber, pharmacy, patient, dose, units, route, frequency, duration, quantity, instructions, product/ingredient, batch where relevant, substitution, status, timestamps, provenance and cancellation reason.

## Non-functional requirements
Security threat modelling, least privilege, tenant isolation, encryption, managed secrets and secure SDLC; measurable availability and recovery objectives; performance budgets for patient search, record retrieval, consultation save, order submission and critical-result workflows; WCAG 2.2 AA web target and native accessibility; versioned APIs and terminology governance; documented exports and migration; telemetry that excludes patient-identifiable and clinical content; automated tests and safe upgrades.

## First-MVP exclusions
No autonomous diagnosis, autonomous prescribing, silent clinical decision support, automated triage/emergency disposition, unvalidated AI-generated notes, unsupervised medication changes or claims of a complete hospital EPR. Any later decision-support or AI feature needs intended-purpose definition, human oversight, hazard analysis, evaluation and regulatory assessment.

## Patient Wellness, Heart Rate & Prescription Prompting
Liberu Patient and mobile/wearable clients support general health tracking alongside clinical care:
- **Heart rate tracking:** Daytime resting/active heart rate, structured exercise-session HR zones, and post-exercise recovery heart rate (`1-min`/`2-min`/`5-min` cooldown) via Apple HealthKit, Android Health Connect, BLE monitors, or manual entry.
- **Results & home vitals logging:** Home blood pressure, blood glucose, SpO2, weight, peak flow, symptoms, and plain-language views of clinician-released lab/diagnostic results.
- **Prescription & adherence prompting:** Scheduled medication reminders, repeat-prescription/refill lead-time prompts, missed-dose guidance, and adherence logs—strictly informational, with zero autonomous prescribing or dose changes and zero PHI in lock-screen push payloads.
- **Provenance separation:** Every patient-logged or wearable measurement carries explicit `patient_manual` or `wearable_*` provenance so clinicians never confuse consumer sensor readings with verified clinical observations.

## Technical specification authority

The authoritative module-by-module design is maintained in [Independent Module Technical Specifications](MODULE-SPECIFICATIONS.md), alongside this product scope and the [cross-project module ownership and duplication analysis](../../architecture/CROSS-PROJECT-MODULE-REUSE.md). Use those documents when implementing package boundaries, data ownership, public contracts, invariants, dependencies and acceptance tests. A specification is not proof that a package is implemented or released.
