# Liberu Health Laravel + Inertia 3 + React 19.2: Liberu Doctor Clinician Workspace

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/doctor-workspace.md) · [Core](../core/doctor-workspace.md) · [API](../api/doctor-workspace.md)

## Presentation & Boundary Contract
- **Scope:** Clinician task queues, consultation cockpit, prescribing & investigation shortcuts, results inbox, and referral tracking.
- **Entities / API:** Consumes `/api/v1/doctor-workspace` (FHIR: `Task, Communication, DiagnosticReport`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Persistent active-patient context guard; track acknowledgement of abnormal/critical results.
