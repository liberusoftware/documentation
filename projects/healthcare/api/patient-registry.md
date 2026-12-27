# Liberu Health API: Patient Registry & Identity Matching

- **Package identifier:** `module-healthcare-patient-registry-api`
- **Route namespace:** `/api/v1/healthcare/patients`
- **FHIR R4 / Exchange:** `Patient, RelatedPerson`
- **Core domain:** [core/patient-registry.md](../core/patient-registry.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** No unsafe automatic merge; persistent patient identity banner; dual-identifier verification before high-risk clinical actions.
