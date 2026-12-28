# Liberu Health Full-Stack Laravel Go: Scheduling & Appointments

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/scheduling-appointments.md) · [Core](../core/scheduling-appointments.md) · [API](../api/scheduling-appointments.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/clinical/appointments` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `schedules, slots, appointments, appointment_participants, attendance_events` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`Schedule, Slot, Appointment`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Prevent double-booking via optimistic concurrency; confirm patient identity on check-in and arrival.
