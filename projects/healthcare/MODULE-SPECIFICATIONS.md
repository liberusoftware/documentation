# Liberu Health — Independent Module Technical Specifications

**Decisions:** both provider and patient markets; UK-first with international-ready profiles; hybrid shared platform with independently deployable products; SaaS, dedicated cloud, private cloud and on-premises deployment. **First product: Liberu Clinical.**  
**Status:** target architecture, not a clinical safety or regulatory compliance claim.

## Architecture contract

Start with a modular monolith and independently versioned domain packages. Keep patient identity separate from login identity, practitioner identity, workforce employment and organisation identity. Resolve tenant, provider, site, care relationship, actor, purpose of use, consent/legal basis and resource sensitivity server-side for every read, write, export, job and cache key.

PostgreSQL is authoritative. Preserve clinical effective time separately from record creation/update time, plus author, source, status, version, provenance, correction reason and signature. Signed clinical content is never silently overwritten. Use immutable access/audit history, least-privilege ABAC, time-limited break-glass with retrospective review, encrypted object storage and PHI-safe telemetry. FHIR R4/UK Core, HL7 v2, DICOM and terminology are interoperability boundaries, not internal domain models.

Liberu Clinical MVP: patient match/registration → appointment/check-in → encounter → signed/versioned note → diagnosis/observations/allergies → optional medication/investigation request → follow-up/referral → approved patient summary. Hospital, Pharmacy, Laboratory and Pharma are staged product families. High-acuity workflows require separate hazard analysis and assurance.

## Independent module contracts

### Shared healthcare foundation

1. **identity-access** — Owns healthcare authentication bindings, MFA/step-up, sessions, OIDC/OAuth2 policy integration and emergency break-glass grants; not patient/practitioner master records. Events: SessionRevoked, BreakGlassGranted, BreakGlassReviewed. Enforce least privilege, purpose/context attributes, expiry, justification, alert and retrospective review. Test cross-tenant denial, stale membership, step-up and expiry.
2. **tenancy-organisations** — Owns provider/legal entities, organisations, sites, departments, locations, wards, rooms, beds, teams and affiliations. Tenant is not the same as provider organisation; users/practitioners may work across sites; patients may receive care from multiple providers. Events: OrganisationRegistered, SiteActivated, CareTeamChanged. Test hierarchy history, affiliations and tenant isolation.
3. **patient-registry** — Owns patient master, identifiers, demographics, contacts, representatives, duplicate candidates and merge/split governance. Email/phone is never a global patient key; matching is explainable; merges require review and preserve source identifiers/history. Events: PatientRegistered, PatientMatchProposed, PatientIdentityMerged. Test false-positive match, merge rollback and representative expiry.
4. **practitioner-registry** — Owns practitioner profile, professional registration, qualifications, specialty, scope and affiliations. Registration is jurisdiction/date-specific; expired or suspended credentials constrain actions; employment is separate. Events: PractitionerCredentialVerified, RegistrationStatusChanged. Test expiry and restricted actions.
5. **consent-governance** — Owns consent directives, legal-basis references, confidentiality restrictions, representative authority, disclosure decisions and data-subject requests. Consent is not the only legal basis for care; record purpose, scope, recipient, interval, withdrawal and basis. Events: ConsentRecorded, ConsentWithdrawn, DisclosureAuthorized. Test withdrawal, proxy expiry and emergency exception.
6. **audit-provenance** — Owns access trail, provenance, signature attestations, version lineage, amendments and audit export. Signed records are immutable; corrections are linked amendments with reason; distinguish view/create/change/sign/export/disclose. Events: ClinicalRecordSigned, ClinicalRecordAmended, SensitiveRecordAccessed. Test tamper detection and amendment lineage.
7. **terminology-services** — Owns terminology packages/versions, concepts, value sets, maps, units and validation. Preserve code system URI, code, display, version and original text; never silently remap historical facts. Supports licensed/authorized SNOMED CT, dm+d, ICD-10, OPCS-4, LOINC and UCUM. Events: TerminologyReleaseImported, ConceptMapPublished. Test inactive concepts, unit conversion and source preservation.
8. **clinical-documents** — Owns classification, patient/encounter association, authorship, signature, version, disclosure and retention metadata; platform Files Media owns bytes. Signed versions immutable; uploads quarantined/scanned; no permanent public URLs. Events: ClinicalDocumentAdded, ClinicalDocumentReleased. Test malware quarantine, access revocation and export redaction.
9. **interoperability-fhir** — Owns endpoint profiles, mapping, validation, routing, correlation, acknowledgements and reconciliation for FHIR R4/UK Core, HL7 v2 and DICOM. Preserve source identifiers/provenance; replay is idempotent; DICOM images stay in PACS/VNA where appropriate and clinical record stores authorized references. Events: InteropMessageReceived, InteropMessageRejected, InteropDeliveryAcknowledged. Test profile validation, duplicate/out-of-order messages and endpoint outage.

### Liberu Clinical

10. **scheduling-appointments** — Owns practitioner/resource schedules, slots, bookings, participants, attendance, cancellation and recall. Use clinic timezone, DST-safe slots and concurrency-safe booking; scheduling does not make clinical decisions. Events: AppointmentBooked, AppointmentCheckedIn, AppointmentCancelled. Test double booking and DST boundaries.
11. **clinical-encounters** — Owns outpatient encounter lifecycle, participants, notes, diagnoses, problems, care plans, referrals and signed versions. Confirm patient/encounter before signing; retain author/time/source/status/correction lineage; track referral receipt. Events: EncounterOpened, ClinicalNoteSigned, ReferralIssued. Test wrong-patient prevention, concurrent edits and amendments.
12. **observations-allergies** — Owns observations, vital signs, units, reference ranges, allergy/intolerance and procedure facts. Preserve value, UCUM unit, method, effective time, performer, source and interpretation; allergy certainty/reaction explicit. Events: ObservationRecorded, AllergyStatusChanged, CriticalObservationFlagged. Test unit validation and corrected observations.
13. **medication-prescribing** — Owns product reference, medication request, prescription items, authorization, reconciliation and patient-reported statement. Separate request, authorization, dispense, administration and reported use; typed dose/route/frequency/duration; preserve product version; alert override requires reason. Events: MedicationRequested, PrescriptionAuthorized, MedicationReconciled. Test dose bounds, interactions and duplicate prescription.

### Liberu Hospital

14. **hospital-adt** — Owns admission, discharge, transfer, bed assignment, ward census and capacity. One active inpatient location at a time; transfers preserve history; blocked/cleaning beds cannot be allocated. Events: PatientAdmitted, BedAllocated, PatientTransferred, PatientDischarged. Test bed races and transfer rollback.
15. **hospital-emergency-theatre** — Owns ED attendance, triage, acuity, queue, theatre booking and perioperative checklist. Triage scales are versioned/local; theatre patient/team/equipment readiness explicit; workflow does not imply validated clinical decision support. Events: EmergencyAttendanceCreated, TriageRecorded, TheatreCaseScheduled. Test escalation and resource conflict.
16. **hospital-nursing-mar** — Owns nursing tasks, observation rounds, care delivery and eMAR. Administration is separate from prescribing/dispensing; record patient, product, dose, route, administrator, time and omission reason; corrections append-only. Events: NursingObservationRecorded, MedicationAdministrationRecorded. Test wrong patient/product/dose/route/time and downtime.

### Liberu Pharmacy

17. **pharmacy-dispensing** — Owns prescription intake, legal/clinical screening, dispense assembly, substitution, counselling and handover. Dispense only against authorized prescription; retain pharmacist intervention/substitution reason. Events: PrescriptionReceived, DispenseAuthorized, MedicationDispensed. Test invalid prescription and partial dispense.
18. **pharmacy-controlled-drugs** — Owns stock, batches, expiry, controlled-drug registers, reconciliation and cold-chain records. Lot traceability; jurisdictional role/witness rules; discrepancy investigation; policy-driven FEFO. Events: StockBatchReceived, ControlledDrugVarianceDetected, ColdChainExcursionDetected. Test negative balance, witness policy and expired stock.

### Liberu Laboratory

19. **laboratory-orders-specimens** — Owns service request intake, priority, collection, specimen/container identity, custody, accession and rejection. Specimen identity differs from patient identity; every custody transfer has actor/time/location. Events: SpecimenCollected, SpecimenAccessioned, SpecimenRejected. Test label mismatch and lost custody.
20. **laboratory-analytics-results** — Owns worklists, instrument run, analytical result, QC, validation, critical escalation and report release. Method/instrument/calibration/QC/units/reference range versioned; preliminary/final/amended distinct; critical recipient acknowledgement tracked. Events: LabResultValidated, CriticalResultEscalated, LabReportReleased. Test failed QC and critical acknowledgement.

### Liberu Pharma

21. **pharma-manufacturing-batch** — Owns product master, formulation, bill of materials, manufacturing order, equipment, material lot and batch genealogy. Recipe version immutable for batch; genealogy bidirectional; material status/expiry gate use. Events: ManufacturingBatchStarted, BatchGenealogyCompleted. Test blocked material and genealogy completeness.
22. **pharma-quality-regulatory** — Owns quality events, deviations, CAPA, change control, validation, stability and submission dossier. Separate author/reviewer/quality release; signature/audit validated; change impact assessed. Events: DeviationOpened, CapaApproved, BatchQualityReleased. Test overdue CAPA and signature chain.
23. **pharma-pharmacovigilance-distribution** — Owns adverse-event case, signal, safety assessment, recall, serialisation reference, shipment and cold-chain excursion. Preserve reporter/source, seriousness, expectedness, causality and timelines; trace recall to batches/recipients. Events: SafetyCaseReceived, RecallInitiated, DistributionExcursionDetected. Test duplicate case and recall traceability.

### Patient, Doctor and enterprise experiences

24. **patient-portal** — Owns portal preferences, proxy requests, secure message threads and release preferences; clinical facts remain in domain modules. Apply identity assurance, representation, consent/legal basis and record-release policy. Events: PatientAccessGranted, ProxyAccessRevoked, PatientMessageSent. Test proxy expiry and unreleased-note concealment.
25. **doctor-workspace** — Owns clinician workspace preferences and rebuildable task queues/projections, not clinical facts. All actions delegate to clinical services; confirm patient context before high-risk action. Test stale task, wrong-patient context and permission revocation.
26. **health-erp-operations** — Owns healthcare-specific invoice/claim orchestration, procurement, workforce/rota integration, assets, contracts and operational reports. Accounting/Billing own their generic authorities; ERP never copies clinical record. Events: HealthcareInvoiceRequested, PurchaseOrderApproved, AssetMaintenanceDue. Test claims reconciliation and PHI minimization.
27. **patient-wellness-wearables** — Owns patient-submitted wellness observations, device provenance, home measurements and wearable ingestion. Distinguish patient/device-derived from clinician-validated observations; record device, algorithm, time and gaps; do not present telemetry as diagnosis. Events: WellnessObservationImported, WearableConnectionRevoked. Test duplicate sync and timezone drift.

## Cross-module contracts and assurance

Patient/practitioner registries publish minimal references, not universal person records. Clinical modules consume terminology, consent, audit and document contracts. Medication request, pharmacy dispense and nursing administration are separate owners. Laboratory results return through validated service-result contracts. Healthcare ERP consumes approved financial/procurement events and never writes clinical tables. Files Media stores bytes; healthcare owns clinical classification, association, access, retention and signatures.

Before deployment require intended-purpose/jurisdiction assessment, clinical safety case and hazard log, clinical risk management, DPIA, threat model, penetration/access-control tests, interoperability conformance, backup/restore and downtime procedures, migration validation, usability/accessibility tests and clinical workflow sign-off. Assess medical-device status per feature and market; do not claim compliance without evidence.
