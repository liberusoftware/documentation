# Liberu Health API: Pharmacy Stock, Batches & Controlled Drugs

- **Package identifier:** `module-healthcare-pharmacy-controlled-drugs-api`
- **Route namespace:** `/api/v1/pharmacy/inventory`
- **FHIR R4 / Exchange:** `MedicationKnowledge, SupplyDelivery`
- **Core domain:** [core/pharmacy-controlled-drugs.md](../core/pharmacy-controlled-drugs.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Append-only controlled-drug register with dual-witness balance checks; block dispensing of expired or recalled batches.
