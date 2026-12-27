# Liberu Health API: Hospital ADT, Wards & Bed Management

- **Package identifier:** `module-healthcare-hospital-adt-api`
- **Route namespace:** `/api/v1/hospital/adt`
- **FHIR R4 / Exchange:** `Encounter (inpatient), Location (ward/bed)`
- **Core domain:** [core/hospital-adt.md](../core/hospital-adt.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Atomic bed allocation/transfer transactions; prevent orphaned active admissions or conflicting bed assignments.
