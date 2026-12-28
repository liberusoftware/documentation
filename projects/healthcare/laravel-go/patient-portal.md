# Liberu Health Full-Stack Laravel Go: Liberu Patient Portal & Self-Service

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/patient-portal.md) · [Core](../core/patient-portal.md) · [API](../api/patient-portal.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/patient-portal` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `portal_accounts, proxy_relationships, patient_messages, release_policies` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`Patient, Appointment, DocumentReference, Consent`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Strong identity proofing; respect record-release embargoes and proxy/representation boundaries; no domain logic in client.
