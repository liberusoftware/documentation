# Liberu Health API: Observations, Vitals, Allergies & Procedures

- **Package identifier:** `module-healthcare-observations-allergies-api`
- **Route namespace:** `/api/v1/clinical/observations`
- **FHIR R4 / Exchange:** `Observation, AllergyIntolerance, Procedure`
- **Core domain:** [core/observations-allergies.md](../core/observations-allergies.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/clinical/observations` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/clinical/observations` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/clinical/observations/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/clinical/observations/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `Observation, AllergyIntolerance, Procedure` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** Enforce UCUM units and reference ranges; highlight active severe allergies persistently across prescribing and clinical views.
