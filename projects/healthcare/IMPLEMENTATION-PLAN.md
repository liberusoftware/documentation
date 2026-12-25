# Liberu Health — Implementation Roadmap

## Delivery strategy
Deliver Liberu Clinical first for private clinics and independent practices. Build the shared healthcare foundation so later hospital, pharmacy, laboratory, pharma and patient/doctor experiences reuse the same contracts. Do not attempt a complete hospital EPR or pharmaceutical QMS in the first release.

## Workstreams
Product discovery and clinical workflow validation; clinical safety/privacy/regulatory applicability; platform foundation (identity, organisations, tenant context, patient/practitioner registries, consent, audit, terminology, documents and notifications); clinical workflows; API/interoperability (OpenAPI, FHIR, HL7 v2, DICOM and terminology); web/mobile/desktop hosts; migration/deployment/operations; subsequent pharmacy, laboratory, hospital, pharma and ERP domains.

## Indicative roadmap
| Phase | Indicative timing | Outcomes |
| --- | --- | --- |
| Discovery and assurance | Months 1–2 | Requirements, intended purpose, safety plan, DPIA work, workflow maps and architecture decisions |
| Platform foundation | Months 3–5 | Tenant/org model, identity, registries, consent/legal basis, audit/provenance, terminology and documents |
| Clinical MVP | Months 6–9 | Outpatient appointment-to-consultation journey, record, diagnosis/observation, medication history, follow-up and controlled exports |
| Interoperability/migration | Months 8–12 | FHIR R4/UK Core mapping, selected HL7 interfaces, import/reconciliation and partner tests |
| Pharmacy/laboratory | Months 10–16 | Prescription/dispense and laboratory order/specimen/result workflows |
| Hospital operations | Months 14–21 | Admissions, beds, wards, transfers, theatre, nursing and discharge in assured increments |
| Pharma | Months 18–26 | Product, batch, quality, regulatory, pharmacovigilance and distribution |
| Patient/doctor/mobile | Months 18–27 | Independent patient/clinician clients, secure mobile and access assurance |
| Enterprise/international | Months 24–30+ | Health ERP, advanced analytics and jurisdictional packs |

Dates are planning estimates, not commitments. Safety assurance, integration access, procurement and validation affect schedule.

## First 90 days
- Establish programme board and accountable clinical safety, privacy, security and product owners.
- Interview clinicians, practice managers, patients and IG stakeholders; map workflows.
- Define intended purpose, MVP exclusions, hazards and DPIA scope.
- Confirm PHP/Laravel baseline and Rust/Go parity requirements; select first deployment topology.
- Complete scope, architecture, technology, safety and implementation documentation.
- Provision first application host from the appropriate Liberu boilerplate once repository creation is available.
- Prove tenant/org, patient/practitioner identity, consent/legal basis, audit and provenance.
- Demonstrate a synthetic-data appointment-to-consultation journey; no production data.

## Engineering milestones
**M0 Governance ready:** product owner, CSO, DPO/IG lead, security lead, architecture owner, hazard log, DPIA plan and intended purpose approved.

**M1 Foundation ready:** tenant isolation, patient/practitioner identity, organisation hierarchy, audit, provenance, consent/legal basis, terminology and document boundaries tested.

**M2 Clinical workflow ready:** end-to-end clinic journey with signed/versioned notes, diagnosis/observation, medication history and follow-up; wrong-patient and record-conflict tests pass.

**M3 Interoperability ready:** OpenAPI contract, FHIR validation, selected partner integration, reconciliation and failure recovery demonstrated.

**M4 Pilot ready:** clinical safety case, security assessment, privacy documentation, migration validation, downtime procedures, training, support, monitoring, backup restore and rollback approved.

**M5 General availability:** pilot findings resolved, service objectives met, support processes proven, customer responsibilities and contracts agreed.

## Definition of done
Domain ownership, API contract, authorization, tenancy, audit/provenance, consent/legal basis, accessibility, error/recovery, tests, migrations, observability, documentation and safety evidence are complete. A passing test is necessary but not sufficient.

## Governance
Programme board: Programme Director, Product Director, Chief Architect, Clinical Safety Officer, DPO/IG Lead, Security Lead, QA/Validation Lead, Engineering Lead, Pharmaceutical Quality Lead and clinical/customer advisory representatives. Maintain ADRs, risk register, dependency map, release evidence and accountable owners for safety requirements.
