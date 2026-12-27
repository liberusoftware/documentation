# Liberu Health API: Laboratory Orders & Specimen Chain of Custody

- **Package identifier:** `module-healthcare-laboratory-orders-specimens-api`
- **Route namespace:** `/api/v1/laboratory/orders`
- **FHIR R4 / Exchange:** `ServiceRequest, Specimen`
- **Core domain:** [core/laboratory-orders-specimens.md](../core/laboratory-orders-specimens.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Strict specimen-to-patient label verification; reject unlabelled/mismatched specimens with auditable incident record.
