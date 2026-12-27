# Liberu Health API: Pharma Product Master & Batch Genealogy

- **Package identifier:** `module-healthcare-pharma-manufacturing-batch-api`
- **Route namespace:** `/api/v1/pharma/manufacturing`
- **FHIR R4 / Exchange:** `MedicinalProductDefinition, Ingredient`
- **Core domain:** [core/pharma-manufacturing-batch.md](../core/pharma-manufacturing-batch.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Full forward/backward lot traceability; equipment calibration/status checks before batch execution.
