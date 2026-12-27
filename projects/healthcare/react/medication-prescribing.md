# Liberu Health Laravel + Inertia 3 + React 19.2: Medication Catalogue & Prescribing

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/medication-prescribing.md) · [Core](../core/medication-prescribing.md) · [API](../api/medication-prescribing.md)

## Presentation & Boundary Contract
- **Scope:** dm+d medication catalogue, prescribing decisions, prescription requests, reconciliation, and interaction/allergy checks.
- **Entities / API:** Consumes `/api/v1/clinical/medications` (FHIR: `Medication, MedicationRequest, MedicationStatement`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Separate request, authorisation, dispense, administration, and patient-reported statement; preserve dose, units, route; require override reason for alerts.
