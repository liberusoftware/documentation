# Liberu Health API: Pharma Product Master & Batch Genealogy

- **Package identifier:** `module-healthcare-pharma-manufacturing-batch-api`
- **Route namespace:** `/api/v1/pharma/manufacturing`
- **FHIR R4 / Exchange:** `MedicinalProductDefinition, Ingredient`
- **Core domain:** [core/pharma-manufacturing-batch.md](../core/pharma-manufacturing-batch.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/pharma/manufacturing` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/pharma/manufacturing` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/pharma/manufacturing/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/pharma/manufacturing/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `MedicinalProductDefinition, Ingredient` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** Full forward/backward lot traceability; equipment calibration/status checks before batch execution.
