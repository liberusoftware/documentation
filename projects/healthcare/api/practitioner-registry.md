# Liberu Health API: Practitioner Registry & Registrations

- **Package identifier:** `module-healthcare-practitioner-registry-api`
- **Route namespace:** `/api/v1/healthcare/practitioners`
- **FHIR R4 / Exchange:** `Practitioner, PractitionerRole`
- **Core domain:** [core/practitioner-registry.md](../core/practitioner-registry.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/healthcare/practitioners` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/healthcare/practitioners` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/healthcare/practitioners/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/healthcare/practitioners/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `Practitioner, PractitionerRole` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** Verify active registration and prescribing authority server-side before allowing clinical sign-off or prescribing.
