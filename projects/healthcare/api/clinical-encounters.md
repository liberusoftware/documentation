# Liberu Health API: Encounters, Notes, Diagnoses & Referrals

- **Package identifier:** `module-healthcare-clinical-encounters-api`
- **Route namespace:** `/api/v1/clinical/encounters`
- **FHIR R4 / Exchange:** `Encounter, Condition, CarePlan, ServiceRequest`
- **Core domain:** [core/clinical-encounters.md](../core/clinical-encounters.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Verify patient and encounter context before signing; track referral destination, transmission ACK, and receipt.
