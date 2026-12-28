# Liberu Health Full-Stack Laravel Go: Pharma Product Master & Batch Genealogy

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/pharma-manufacturing-batch.md) · [Core](../core/pharma-manufacturing-batch.md) · [API](../api/pharma-manufacturing-batch.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/pharma/manufacturing` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `medicinal_products, formulations, manufacturing_orders, material_lots, batches, batch_genealogy` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`MedicinalProductDefinition, Ingredient`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Full forward/backward lot traceability; equipment calibration/status checks before batch execution.
