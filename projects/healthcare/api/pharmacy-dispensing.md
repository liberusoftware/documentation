# Liberu Health API: Pharmacy Dispensing & Clinical Screening

- **Package identifier:** `module-healthcare-pharmacy-dispensing-api`
- **Route namespace:** `/api/v1/pharmacy/dispensing`
- **FHIR R4 / Exchange:** `MedicationDispense, Task`
- **Core domain:** [core/pharmacy-dispensing.md](../core/pharmacy-dispensing.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/pharmacy/dispensing` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/pharmacy/dispensing` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/pharmacy/dispensing/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/pharmacy/dispensing/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `MedicationDispense, Task` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** Never auto-substitute outside approved policy; enforce pharmacist clinical/legal check gate before release.
