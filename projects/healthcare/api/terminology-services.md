# Liberu Health API: Terminology & Code Systems

- **Package identifier:** `module-healthcare-terminology-services-api`
- **Route namespace:** `/api/v1/healthcare/terminology`
- **FHIR R4 / Exchange:** `CodeSystem, ValueSet, ConceptMap`
- **Core domain:** [core/terminology-services.md](../core/terminology-services.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Pin terminology release versions per record; preserve original code, system version, and display text.
