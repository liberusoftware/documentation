# Liberu Health API: Pharmacovigilance, Recalls & GDP Distribution

- **Package identifier:** `module-healthcare-pharma-pharmacovigilance-distribution-api`
- **Route namespace:** `/api/v1/pharma/pharmacovigilance`
- **FHIR R4 / Exchange:** `AdverseEvent, SupplyDelivery`
- **Core domain:** [core/pharma-pharmacovigilance-distribution.md](../core/pharma-pharmacovigilance-distribution.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Rapid batch recall propagation to pharmacy/hospital stock; tamper-evident excursion logging.
