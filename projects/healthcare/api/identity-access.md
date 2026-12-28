# Liberu Health API: Identity & Access Governance

- **Package identifier:** `module-healthcare-identity-access-api`
- **Route namespace:** `/api/v1/healthcare/identity`
- **FHIR R4 / Exchange:** `N/A (OIDC/OAuth2 + SMART on FHIR scopes)`
- **Core domain:** [core/identity-access.md](../core/identity-access.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/healthcare/identity` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/healthcare/identity` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/healthcare/identity/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/healthcare/identity/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `N/A (OIDC/OAuth2 + SMART on FHIR scopes)` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** Mandatory MFA for workforce; break-glass requires explicit reason, bounded duration, immediate alert, and retrospective CSO/IG review.
