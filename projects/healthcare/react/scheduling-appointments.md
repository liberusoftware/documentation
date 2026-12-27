# Liberu Health Laravel + Inertia 3 + React 19.2: Scheduling & Appointments

- **Host repository:** [`project-healthcare-laravel-inertia-react`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-react)
- **Authoritative specs:** [Feature](../features/scheduling-appointments.md) · [Core](../core/scheduling-appointments.md) · [API](../api/scheduling-appointments.md)

## Presentation & Boundary Contract
- **Scope:** Clinician schedules, bookable slots, outpatient appointments, check-in, attendance tracking, and follow-up recall.
- **Entities / API:** Consumes `/api/v1/clinical/appointments` (FHIR: `Schedule, Slot, Appointment`) or server-allowlisted props/actions; never duplicates clinical domain rules, authorization, or tenant policy on the client.
- **UI & Accessibility:** Implement loading, empty, validation (`422`), denied (`403`), conflict (`409`/`412`), and WCAG 2.2 AA / native accessibility states; exclude PHI from analytics, URLs, crash reports, and ordinary logs.
- **Safety:** Prevent double-booking via optimistic concurrency; confirm patient identity on check-in and arrival.
