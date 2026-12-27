# Liberu Health Laravel + Inertia 3 + React 19.2: Emergency Department & Theatre Workflows

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/hospital-emergency-theatre.md) · [Core](../core/hospital-emergency-theatre.md) · [API](../api/hospital-emergency-theatre.md)

## Presentation & Boundary Contract
- **Scope:** ED triage/acuity tracking, resus/cubicle board, operating theatre scheduling, and perioperative checklists.
- **Entities / API:** Consumes `/api/v1/hospital/acute` (FHIR: `Encounter, Procedure, Task`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** High-acuity hazard controls; no autonomous triage disposition; mandatory WHO surgical safety checklist states.
