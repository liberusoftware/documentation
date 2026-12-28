# Liberu Health Full-Stack Laravel Go: Pharmacy Dispensing & Clinical Screening

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/pharmacy-dispensing.md) · [Core](../core/pharmacy-dispensing.md) · [API](../api/pharmacy-dispensing.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/pharmacy/dispensing` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `dispense_orders, clinical_checks, dispenses, substitutions, counselling_records, claims` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`MedicationDispense, Task`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Never auto-substitute outside approved policy; enforce pharmacist clinical/legal check gate before release.
