# Liberu Health API: Practitioner Registry & Registrations

- **Package identifier:** `module-healthcare-practitioner-registry-api`
- **Route namespace:** `/api/v1/healthcare/practitioners`
- **FHIR R4 / Exchange:** `Practitioner, PractitionerRole`
- **Core domain:** [core/practitioner-registry.md](../core/practitioner-registry.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Verify active registration and prescribing authority server-side before allowing clinical sign-off or prescribing.
