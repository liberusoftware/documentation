# Liberu Health API: Identity & Access Governance

- **Package identifier:** `module-healthcare-identity-access-api`
- **Route namespace:** `/api/v1/healthcare/identity`
- **FHIR R4 / Exchange:** `N/A (OIDC/OAuth2 + SMART on FHIR scopes)`
- **Core domain:** [core/identity-access.md](../core/identity-access.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Mandatory MFA for workforce; break-glass requires explicit reason, bounded duration, immediate alert, and retrospective CSO/IG review.
