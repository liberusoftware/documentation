# Liberu Health Full-Stack Laravel Go: Laboratory Orders & Specimen Chain of Custody

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/laboratory-orders-specimens.md) · [Core](../core/laboratory-orders-specimens.md) · [API](../api/laboratory-orders-specimens.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/laboratory/orders` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `lab_orders, specimens, specimen_containers, custody_events, accession_records` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`ServiceRequest, Specimen`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Strict specimen-to-patient label verification; reject unlabelled/mismatched specimens with auditable incident record.
