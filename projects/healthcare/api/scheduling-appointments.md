# Liberu Health API: Scheduling & Appointments

- **Package identifier:** `module-healthcare-scheduling-appointments-api`
- **Route namespace:** `/api/v1/clinical/appointments`
- **FHIR R4 / Exchange:** `Schedule, Slot, Appointment`
- **Core domain:** [core/scheduling-appointments.md](../core/scheduling-appointments.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Prevent double-booking via optimistic concurrency; confirm patient identity on check-in and arrival.
