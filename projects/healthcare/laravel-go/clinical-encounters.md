# Liberu Health Full-Stack Laravel Go: Encounters, Notes, Diagnoses & Referrals

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/clinical-encounters.md) · [Core](../core/clinical-encounters.md) · [API](../api/clinical-encounters.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/clinical/encounters` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `encounters, clinical_notes, note_versions, diagnoses, care_plans, referrals` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`Encounter, Condition, CarePlan, ServiceRequest`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Verify patient and encounter context before signing; track referral destination, transmission ACK, and receipt.
