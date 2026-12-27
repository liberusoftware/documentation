# Liberu Health API: Pharma QMS, Deviations, CAPA & Submissions

- **Package identifier:** `module-healthcare-pharma-quality-regulatory-api`
- **Route namespace:** `/api/v1/pharma/quality`
- **FHIR R4 / Exchange:** `RegulatedAuthorization, Task`
- **Core domain:** [core/pharma-quality-regulatory.md](../core/pharma-quality-regulatory.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** GMP/validated-system audit trails (21 CFR Part 11 / Annex 11 principles); electronic signatures for QP batch release.
