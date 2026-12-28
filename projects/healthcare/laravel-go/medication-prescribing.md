# Liberu Health Full-Stack Laravel Go: Medication Catalogue & Prescribing

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/medication-prescribing.md) · [Core](../core/medication-prescribing.md) · [API](../api/medication-prescribing.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/clinical/medications` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `medication_products, medication_requests, prescription_items, medication_statements, reconciliations` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`Medication, MedicationRequest, MedicationStatement`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Separate request, authorisation, dispense, administration, and patient-reported statement; preserve dose, units, route; require override reason for alerts.
