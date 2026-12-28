# Liberu Health Full-Stack Laravel Go: Nursing Observations & eMAR

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/hospital-nursing-mar.md) · [Core](../core/hospital-nursing-mar.md) · [API](../api/hospital-nursing-mar.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/hospital/nursing` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `nursing_observations, early_warning_scores, medication_administrations, mar_schedules` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`Observation, MedicationAdministration`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Closed-loop patient + medication barcode/dual-ID verification; explicit witness/co-signature for high-risk administrations.
