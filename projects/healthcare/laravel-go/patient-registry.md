# Liberu Health Full-Stack Laravel Go: Patient Registry & Identity Matching

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/patient-registry.md) · [Core](../core/patient-registry.md) · [API](../api/patient-registry.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/healthcare/patients` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `patients, patient_identifiers, patient_names, patient_addresses, representatives, identity_matches` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`Patient, RelatedPerson`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** No unsafe automatic merge; persistent patient identity banner; dual-identifier verification before high-risk clinical actions.
