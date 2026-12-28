# Liberu Health API: Liberu Health ERP (Finance, Workforce & Assets)

- **Package identifier:** `module-healthcare-health-erp-operations-api`
- **Route namespace:** `/api/v1/health-erp`
- **FHIR R4 / Exchange:** `Claim, Coverage, Device, Account`
- **Core domain:** [core/health-erp-operations.md](../core/health-erp-operations.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/health-erp` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/health-erp` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/health-erp/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/health-erp/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `Claim, Coverage, Device, Account` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** Reuse Liberu Accounting/ERP contracts; segregate financial billing from clinical record mutation; full auditability.
