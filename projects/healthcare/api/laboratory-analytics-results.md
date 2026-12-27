# Liberu Health API: Laboratory Analytics, QC & Result Escalation

- **Package identifier:** `module-healthcare-laboratory-analytics-results-api`
- **Route namespace:** `/api/v1/laboratory/results`
- **FHIR R4 / Exchange:** `DiagnosticReport, Observation`
- **Core domain:** [core/laboratory-analytics-results.md](../core/laboratory-analytics-results.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Model units, reference ranges, and method explicitly; critical results require tracked clinician acknowledgement and escalation.
