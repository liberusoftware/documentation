# Liberu Health Laravel + Inertia 3 + React 19.2: Liberu Patient Portal & Self-Service

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/patient-portal.md) · [Core](../core/patient-portal.md) · [API](../api/patient-portal.md)

## Presentation & Boundary Contract
- **Scope:** Patient-facing record summaries, appointment booking/viewing, secure messaging, consent management, and proxy access.
- **Entities / API:** Consumes `/api/v1/patient-portal` (FHIR: `Patient, Appointment, DocumentReference, Consent`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Strong identity proofing; respect record-release embargoes and proxy/representation boundaries; no domain logic in client.
