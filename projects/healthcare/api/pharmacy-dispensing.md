# Liberu Health API: Pharmacy Dispensing & Clinical Screening

- **Package identifier:** `module-healthcare-pharmacy-dispensing-api`
- **Route namespace:** `/api/v1/pharmacy/dispensing`
- **FHIR R4 / Exchange:** `MedicationDispense, Task`
- **Core domain:** [core/pharmacy-dispensing.md](../core/pharmacy-dispensing.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Never auto-substitute outside approved policy; enforce pharmacist clinical/legal check gate before release.
