# Liberu Health API: Pharma QMS, Deviations, CAPA & Submissions

- **Package identifier:** `module-healthcare-pharma-quality-regulatory-api`
- **Route namespace:** `/api/v1/pharma/quality`
- **FHIR R4 / Exchange:** `RegulatedAuthorization, Task`
- **Core domain:** [core/pharma-quality-regulatory.md](../core/pharma-quality-regulatory.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/pharma/quality` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/pharma/quality` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/pharma/quality/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/pharma/quality/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `RegulatedAuthorization, Task` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** GMP/validated-system audit trails (21 CFR Part 11 / Annex 11 principles); electronic signatures for QP batch release.
