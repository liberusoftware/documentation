# Liberu Health Full-Stack Laravel Go: Emergency Department & Theatre Workflows

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/hospital-emergency-theatre.md) · [Core](../core/hospital-emergency-theatre.md) · [API](../api/hospital-emergency-theatre.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/hospital/acute` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `ed_attendances, triage_assessments, theatre_sessions, surgical_cases, perioperative_checklists` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`Encounter, Procedure, Task`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** High-acuity hazard controls; no autonomous triage disposition; mandatory WHO surgical safety checklist states.
