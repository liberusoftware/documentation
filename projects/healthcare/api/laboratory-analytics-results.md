# Liberu Health API: Laboratory Analytics, QC & Result Escalation

- **Package identifier:** `module-healthcare-laboratory-analytics-results-api`
- **Route namespace:** `/api/v1/laboratory/results`
- **FHIR R4 / Exchange:** `DiagnosticReport, Observation`
- **Core domain:** [core/laboratory-analytics-results.md](../core/laboratory-analytics-results.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/laboratory/results` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/laboratory/results` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/laboratory/results/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/laboratory/results/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `DiagnosticReport, Observation` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** Model units, reference ranges, and method explicitly; critical results require tracked clinician acknowledgement and escalation.
