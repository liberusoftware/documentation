# Liberu Health API: Medication Catalogue & Prescribing

- **Package identifier:** `module-healthcare-medication-prescribing-api`
- **Route namespace:** `/api/v1/clinical/medications`
- **FHIR R4 / Exchange:** `Medication, MedicationRequest, MedicationStatement`
- **Core domain:** [core/medication-prescribing.md](../core/medication-prescribing.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/clinical/medications` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/clinical/medications` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/clinical/medications/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/clinical/medications/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `Medication, MedicationRequest, MedicationStatement` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** Separate request, authorisation, dispense, administration, and patient-reported statement; preserve dose, units, route; require override reason for alerts.
