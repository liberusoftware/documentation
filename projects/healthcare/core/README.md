# Liberu Health — Core Domain Modules

Authoritative domain aggregates, value objects, migrations, policies, actions, queries, and outbox events. See the [independent module technical specifications](../MODULE-SPECIFICATIONS.md) for module contracts, safety invariants, dependencies and verification requirements.

| Module | Product Family | Scope |
| --- | --- | --- |
| [Identity & Access Governance](identity-access.md) | Shared Foundation | Workforce & patient authentication, MFA, OIDC/OAuth2, RBAC+ABAC policy evaluation, step-up auth, and time-limited break-glass access. |
| [Tenancy, Organisations & Locations](tenancy-organisations.md) | Shared Foundation | Platform tenants, provider organisations, legal entities, hospital sites, clinics, departments, wards, rooms, beds, and care teams. |
| [Patient Registry & Identity Matching](patient-registry.md) | Shared Foundation | Master patient index, demographics, NHS/national identifiers, contacts, representatives, and governed duplicate resolution. |
| [Practitioner Registry & Registrations](practitioner-registry.md) | Shared Foundation | Clinician profiles, professional registrations (GMC, NMC, GPhC, HCPC), qualifications, specialties, and site affiliations. |
| [Consent, Legal Basis & Disclosure](consent-governance.md) | Shared Foundation | Patient consent records, UK GDPR Article 6/9 legal bases, confidentiality flags, disclosure logs, and data-subject rights. |
| [Audit, Provenance & Record Signing](audit-provenance.md) | Shared Foundation | Append-only tamper-evident clinical audit log, record provenance, digital signatures, version history, and amendment reasons. |
| [Terminology & Code Systems](terminology-services.md) | Shared Foundation | Versioned clinical terminologies (SNOMED CT, dm+d, ICD-10, OPCS-4, LOINC, UCUM), value sets, and concept mappings. |
| [Clinical Documents & Attachments](clinical-documents.md) | Shared Foundation | Structured clinical documents, letters, PDF/CDA generation, scanned attachments, and encrypted object-storage metadata. |
| [Interoperability (FHIR R4, HL7 v2, DICOM)](interoperability-fhir.md) | Shared Foundation | External protocol adapters for FHIR R4/UK Core, HL7 v2 messaging, DICOM/PACS imaging references, and reconciliation. |
| [Scheduling & Appointments](scheduling-appointments.md) | Liberu Clinical | Clinician schedules, bookable slots, outpatient appointments, check-in, attendance tracking, and follow-up recall. |
| [Encounters, Notes, Diagnoses & Referrals](clinical-encounters.md) | Liberu Clinical | Outpatient encounter lifecycle, signed consultation notes, problem lists, diagnoses, care plans, and referrals. |
| [Observations, Vitals, Allergies & Procedures](observations-allergies.md) | Liberu Clinical | Vital signs, clinical observations with UCUM units, allergies/adverse reactions, intolerances, and clinical procedures. |
| [Medication Catalogue & Prescribing](medication-prescribing.md) | Liberu Clinical | dm+d medication catalogue, prescribing decisions, prescription requests, reconciliation, and interaction/allergy checks. |
| [Hospital ADT, Wards & Bed Management](hospital-adt.md) | Liberu Hospital | Inpatient admissions, discharges, inter-ward transfers, ward capacity, bed allocation, and discharge planning. |
| [Emergency Department & Theatre Workflows](hospital-emergency-theatre.md) | Liberu Hospital | ED triage/acuity tracking, resus/cubicle board, operating theatre scheduling, and perioperative checklists. |
| [Nursing Observations & eMAR](hospital-nursing-mar.md) | Liberu Hospital | Inpatient nursing observations (NEWS2), care rounding, and electronic Medication Administration Record (eMAR). |
| [Pharmacy Dispensing & Clinical Screening](pharmacy-dispensing.md) | Liberu Pharmacy | Prescription intake, patient/prescriber verification, clinical/legal checks, dispensing, substitution, and counselling. |
| [Pharmacy Stock, Batches & Controlled Drugs](pharmacy-controlled-drugs.md) | Liberu Pharmacy | Pharmacy inventory, batch/expiry traceability, controlled-drug registers, balance reconciliation, and cold-chain logs. |
| [Laboratory Orders & Specimen Chain of Custody](laboratory-orders-specimens.md) | Liberu Laboratory | Investigation order intake, priority routing, specimen collection, labelling, chain of custody, and accessioning. |
| [Laboratory Analytics, QC & Result Escalation](laboratory-analytics-results.md) | Liberu Laboratory | Analytical worklists, instrument interfaces, quality control, result validation, critical-result escalation, and reports. |
| [Pharma Product Master & Batch Genealogy](pharma-manufacturing-batch.md) | Liberu Pharma | Medicinal product master data, active substances, formulations, manufacturing orders, materials, equipment, and batch genealogy. |
| [Pharma QMS, Deviations, CAPA & Submissions](pharma-quality-regulatory.md) | Liberu Pharma | In-process controls, deviations, CAPA, change control, QP quality release, stability studies, and regulatory submissions. |
| [Pharmacovigilance, Recalls & GDP Distribution](pharma-pharmacovigilance-distribution.md) | Liberu Pharma | Safety signals, adverse-event case processing, product recalls, serialisation, GDP distribution, and cold-chain monitoring. |
| [Liberu Patient Portal & Self-Service](patient-portal.md) | Liberu Patient | Patient-facing record summaries, appointment booking/viewing, secure messaging, consent management, and proxy access. |
| [Liberu Doctor Clinician Workspace](doctor-workspace.md) | Liberu Doctor | Clinician task queues, consultation cockpit, prescribing & investigation shortcuts, results inbox, and referral tracking. |
| [Liberu Health ERP (Finance, Workforce & Assets)](health-erp-operations.md) | Liberu Health ERP | Healthcare billing/insurer claims, procurement, workforce/rota interfaces, medical-device assets, contracts, and reporting. |
| [Patient Wellness, Heart Rate & Wearable Telemetry](patient-wellness-wearables.md) | Liberu Patient & General Health | Daily patient-logged wellness, resting/active/exercise/post-exercise recovery heart rate tracking, wearable/HealthKit/Health Connect ingestion, home vitals (BP, glucose, SpO2, weight), and medication adherence/refill prompts. |
