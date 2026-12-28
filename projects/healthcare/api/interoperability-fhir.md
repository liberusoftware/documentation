# Liberu Health API: Interoperability (FHIR R4, HL7 v2, DICOM)

- **Package identifier:** `module-healthcare-interoperability-fhir-api`
- **Route namespace:** `/fhir/R4 & /api/v1/healthcare/interoperability`
- **FHIR R4 / Exchange:** `Bundle, CapabilityStatement, ImagingStudy`
- **Core domain:** [core/interoperability-fhir.md](../core/interoperability-fhir.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/fhir/R4` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/fhir/R4` | Create record (`Idempotency-Key` required) |
| `GET` | `/fhir/R4/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/fhir/R4/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `Bundle, CapabilityStatement, ImagingStudy` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** Pin UK Core profiles; store imaging binaries in PACS/VNA; idempotent message ingestion with dead-letter reconciliation.
