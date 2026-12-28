# Liberu Health API: Emergency Department & Theatre Workflows

- **Package identifier:** `module-healthcare-hospital-emergency-theatre-api`
- **Route namespace:** `/api/v1/hospital/acute`
- **FHIR R4 / Exchange:** `Encounter, Procedure, Task`
- **Core domain:** [core/hospital-emergency-theatre.md](../core/hospital-emergency-theatre.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/hospital/acute` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/hospital/acute` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/hospital/acute/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/hospital/acute/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `Encounter, Procedure, Task` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** High-acuity hazard controls; no autonomous triage disposition; mandatory WHO surgical safety checklist states.
