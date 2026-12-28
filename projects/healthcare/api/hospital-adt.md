# Liberu Health API: Hospital ADT, Wards & Bed Management

- **Package identifier:** `module-healthcare-hospital-adt-api`
- **Route namespace:** `/api/v1/hospital/adt`
- **FHIR R4 / Exchange:** `Encounter (inpatient), Location (ward/bed)`
- **Core domain:** [core/hospital-adt.md](../core/hospital-adt.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/hospital/adt` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/hospital/adt` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/hospital/adt/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/hospital/adt/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `Encounter (inpatient), Location (ward/bed)` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** Atomic bed allocation/transfer transactions; prevent orphaned active admissions or conflicting bed assignments.
