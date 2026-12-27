# Liberu Health API: Nursing Observations & eMAR

- **Package identifier:** `module-healthcare-hospital-nursing-mar-api`
- **Route namespace:** `/api/v1/hospital/nursing`
- **FHIR R4 / Exchange:** `Observation, MedicationAdministration`
- **Core domain:** [core/hospital-nursing-mar.md](../core/hospital-nursing-mar.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Closed-loop patient + medication barcode/dual-ID verification; explicit witness/co-signature for high-risk administrations.
