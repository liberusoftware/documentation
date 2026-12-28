# Liberu Health Full-Stack Laravel Go: Terminology & Code Systems

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/terminology-services.md) · [Core](../core/terminology-services.md) · [API](../api/terminology-services.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/healthcare/terminology` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `code_systems, code_system_versions, concepts, value_sets, concept_maps` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`CodeSystem, ValueSet, ConceptMap`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Pin terminology release versions per record; preserve original code, system version, and display text.
