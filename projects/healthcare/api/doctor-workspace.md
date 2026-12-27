# Liberu Health API: Liberu Doctor Clinician Workspace

- **Package identifier:** `module-healthcare-doctor-workspace-api`
- **Route namespace:** `/api/v1/doctor-workspace`
- **FHIR R4 / Exchange:** `Task, Communication, DiagnosticReport`
- **Core domain:** [core/doctor-workspace.md](../core/doctor-workspace.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Persistent active-patient context guard; track acknowledgement of abnormal/critical results.
