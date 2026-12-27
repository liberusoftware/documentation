# Liberu Health API: Audit, Provenance & Record Signing

- **Package identifier:** `module-healthcare-audit-provenance-api`
- **Route namespace:** `/api/v1/healthcare/audit`
- **FHIR R4 / Exchange:** `Provenance, AuditEvent`
- **Core domain:** [core/audit-provenance.md](../core/audit-provenance.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Signed clinical records are immutable; corrections create versioned superseding records with author, timestamp, and reason; no PHI in ordinary logs.
