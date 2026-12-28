# Liberu Health Full-Stack Laravel Go: Pharmacy Stock, Batches & Controlled Drugs

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/pharmacy-controlled-drugs.md) · [Core](../core/pharmacy-controlled-drugs.md) · [API](../api/pharmacy-controlled-drugs.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/pharmacy/inventory` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `pharmacy_stock_items, stock_batches, controlled_drug_registers, cd_reconciliations, cold_chain_logs` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`MedicationKnowledge, SupplyDelivery`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Append-only controlled-drug register with dual-witness balance checks; block dispensing of expired or recalled batches.
