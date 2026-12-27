# Liberu Health Laravel + Inertia 3 + React 19.2: Laboratory Orders & Specimen Chain of Custody

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/laboratory-orders-specimens.md) · [Core](../core/laboratory-orders-specimens.md) · [API](../api/laboratory-orders-specimens.md)

## Presentation & Boundary Contract
- **Scope:** Investigation order intake, priority routing, specimen collection, labelling, chain of custody, and accessioning.
- **Entities / API:** Consumes `/api/v1/laboratory/orders` (FHIR: `ServiceRequest, Specimen`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Strict specimen-to-patient label verification; reject unlabelled/mismatched specimens with auditable incident record.
