# Liberu Health API: Encounters, Notes, Diagnoses & Referrals

- **Package identifier:** `module-healthcare-clinical-encounters-api`
- **Route namespace:** `/api/v1/clinical/encounters`
- **FHIR R4 / Exchange:** `Encounter, Condition, CarePlan, ServiceRequest`
- **Core domain:** [core/clinical-encounters.md](../core/clinical-encounters.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/clinical/encounters` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/clinical/encounters` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/clinical/encounters/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/clinical/encounters/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `Encounter, Condition, CarePlan, ServiceRequest` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** Verify patient and encounter context before signing; track referral destination, transmission ACK, and receipt.
