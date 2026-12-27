# Liberu Health Laravel + Inertia 3 + React 19.2: Patient Registry & Identity Matching

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/patient-registry.md) · [Core](../core/patient-registry.md) · [API](../api/patient-registry.md)

## Presentation & Boundary Contract
- **Scope:** Master patient index, demographics, NHS/national identifiers, contacts, representatives, and governed duplicate resolution.
- **Entities / API:** Consumes `/api/v1/healthcare/patients` (FHIR: `Patient, RelatedPerson`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** No unsafe automatic merge; persistent patient identity banner; dual-identifier verification before high-risk clinical actions.
