# Liberu Health API: Laboratory Orders & Specimen Chain of Custody

- **Package identifier:** `module-healthcare-laboratory-orders-specimens-api`
- **Route namespace:** `/api/v1/laboratory/orders`
- **FHIR R4 / Exchange:** `ServiceRequest, Specimen`
- **Core domain:** [core/laboratory-orders-specimens.md](../core/laboratory-orders-specimens.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/laboratory/orders` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/laboratory/orders` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/laboratory/orders/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/laboratory/orders/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `ServiceRequest, Specimen` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** Strict specimen-to-patient label verification; reject unlabelled/mismatched specimens with auditable incident record.
