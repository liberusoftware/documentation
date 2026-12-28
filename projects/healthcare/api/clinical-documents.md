# Liberu Health API: Clinical Documents & Attachments

- **Package identifier:** `module-healthcare-clinical-documents-api`
- **Route namespace:** `/api/v1/healthcare/documents`
- **FHIR R4 / Exchange:** `DocumentReference, Binary`
- **Core domain:** [core/clinical-documents.md](../core/clinical-documents.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/healthcare/documents` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/healthcare/documents` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/healthcare/documents/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/healthcare/documents/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `DocumentReference, Binary` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** Encrypted object storage; virus/MIME scanning on upload; signed-document immutability and access-controlled downloads.
