# Liberu Health API: Liberu Patient Portal & Self-Service

- **Package identifier:** `module-healthcare-patient-portal-api`
- **Route namespace:** `/api/v1/patient-portal`
- **FHIR R4 / Exchange:** `Patient, Appointment, DocumentReference, Consent`
- **Core domain:** [core/patient-portal.md](../core/patient-portal.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Strong identity proofing; respect record-release embargoes and proxy/representation boundaries; no domain logic in client.
