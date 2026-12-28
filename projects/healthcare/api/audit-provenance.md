# Liberu Health API: Audit, Provenance & Record Signing

- **Package identifier:** `module-healthcare-audit-provenance-api`
- **Route namespace:** `/api/v1/healthcare/audit`
- **FHIR R4 / Exchange:** `Provenance, AuditEvent`
- **Core domain:** [core/audit-provenance.md](../core/audit-provenance.md)

## OpenAPI 3.1 & FHIR R4 Endpoints
| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/healthcare/audit` | Cursor-paginated list with ABAC/consent filtering |
| `POST` | `/api/v1/healthcare/audit` | Create record (`Idempotency-Key` required) |
| `GET` | `/api/v1/healthcare/audit/{id}` | Fetch single record with `ETag` (`404` on cross-tenant) |
| `PATCH` | `/api/v1/healthcare/audit/{id}` | Partial update (`If-Match` optimistic concurrency) |

## HTTP, Security & Interoperability Contract
- **DTOs & Serialization:** Explicit `snake_case` request/response DTOs (never serialize ORM models) + UK Core / FHIR R4 `Provenance, AuditEvent` profile mapping where applicable.
- **Errors & Rate Limits:** RFC 9457 Problem Details (`application/problem+json`) for `400`, `401`, `403`, `404`, `409`, `412`, `422`, `429` with `X-Correlation-ID` and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum scoped tokens (SMART on FHIR scopes where applicable); server-resolved `tenant_id` / `organisation_id` / `site_id`.
- **Safety & Audit:** Signed clinical records are immutable; corrections create versioned superseding records with author, timestamp, and reason; no PHI in ordinary logs.
