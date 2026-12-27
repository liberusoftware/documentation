# Liberu Health API: Medication Catalogue & Prescribing

- **Package identifier:** `module-healthcare-medication-prescribing-api`
- **Route namespace:** `/api/v1/clinical/medications`
- **FHIR R4 / Exchange:** `Medication, MedicationRequest, MedicationStatement`
- **Core domain:** [core/medication-prescribing.md](../core/medication-prescribing.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Separate request, authorisation, dispense, administration, and patient-reported statement; preserve dose, units, route; require override reason for alerts.
