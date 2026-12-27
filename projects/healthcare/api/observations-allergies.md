# Liberu Health API: Observations, Vitals, Allergies & Procedures

- **Package identifier:** `module-healthcare-observations-allergies-api`
- **Route namespace:** `/api/v1/clinical/observations`
- **FHIR R4 / Exchange:** `Observation, AllergyIntolerance, Procedure`
- **Core domain:** [core/observations-allergies.md](../core/observations-allergies.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Enforce UCUM units and reference ranges; highlight active severe allergies persistently across prescribing and clinical views.
