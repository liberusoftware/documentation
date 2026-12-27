# Liberu Health Laravel + Inertia 3 + React 19.2: Encounters, Notes, Diagnoses & Referrals

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/clinical-encounters.md) · [Core](../core/clinical-encounters.md) · [API](../api/clinical-encounters.md)

## Presentation & Boundary Contract
- **Scope:** Outpatient encounter lifecycle, signed consultation notes, problem lists, diagnoses, care plans, and referrals.
- **Entities / API:** Consumes `/api/v1/clinical/encounters` (FHIR: `Encounter, Condition, CarePlan, ServiceRequest`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Verify patient and encounter context before signing; track referral destination, transmission ACK, and receipt.
