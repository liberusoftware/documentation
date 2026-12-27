# Liberu Health API: Liberu Health ERP (Finance, Workforce & Assets)

- **Package identifier:** `module-healthcare-health-erp-operations-api`
- **Route namespace:** `/api/v1/health-erp`
- **FHIR R4 / Exchange:** `Claim, Coverage, Device, Account`
- **Core domain:** [core/health-erp-operations.md](../core/health-erp-operations.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Reuse Liberu Accounting/ERP contracts; segregate financial billing from clinical record mutation; full auditability.
