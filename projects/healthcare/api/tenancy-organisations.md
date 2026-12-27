# Liberu Health API: Tenancy, Organisations & Locations

- **Package identifier:** `module-healthcare-tenancy-organisations-api`
- **Route namespace:** `/api/v1/healthcare/organisations`
- **FHIR R4 / Exchange:** `Organization, Location, CareTeam`
- **Core domain:** [core/tenancy-organisations.md](../core/tenancy-organisations.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Fail-closed server-side tenant/site context resolution; PostgreSQL RLS defense-in-depth; cross-tenant lookups return 404.
