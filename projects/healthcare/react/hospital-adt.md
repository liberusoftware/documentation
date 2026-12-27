# Liberu Health Laravel + Inertia 3 + React 19.2: Hospital ADT, Wards & Bed Management

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/hospital-adt.md) · [Core](../core/hospital-adt.md) · [API](../api/hospital-adt.md)

## Presentation & Boundary Contract
- **Scope:** Inpatient admissions, discharges, inter-ward transfers, ward capacity, bed allocation, and discharge planning.
- **Entities / API:** Consumes `/api/v1/hospital/adt` (FHIR: `Encounter (inpatient), Location (ward/bed)`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Atomic bed allocation/transfer transactions; prevent orphaned active admissions or conflicting bed assignments.
