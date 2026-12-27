# Liberu Health API: Emergency Department & Theatre Workflows

- **Package identifier:** `module-healthcare-hospital-emergency-theatre-api`
- **Route namespace:** `/api/v1/hospital/acute`
- **FHIR R4 / Exchange:** `Encounter, Procedure, Task`
- **Core domain:** [core/hospital-emergency-theatre.md](../core/hospital-emergency-theatre.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** High-acuity hazard controls; no autonomous triage disposition; mandatory WHO surgical safety checklist states.
