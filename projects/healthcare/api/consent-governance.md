# Liberu Health API: Consent, Legal Basis & Disclosure

- **Package identifier:** `module-healthcare-consent-governance-api`
- **Route namespace:** `/api/v1/healthcare/consent`
- **FHIR R4 / Exchange:** `Consent`
- **Core domain:** [core/consent-governance.md](../core/consent-governance.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Separate consent from statutory/care legal basis; enforce confidentiality flags across APIs, exports, and search.
