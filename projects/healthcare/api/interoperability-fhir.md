# Liberu Health API: Interoperability (FHIR R4, HL7 v2, DICOM)

- **Package identifier:** `module-healthcare-interoperability-fhir-api`
- **Route namespace:** `/fhir/R4 & /api/v1/healthcare/interoperability`
- **FHIR R4 / Exchange:** `Bundle, CapabilityStatement, ImagingStudy`
- **Core domain:** [core/interoperability-fhir.md](../core/interoperability-fhir.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Pin UK Core profiles; store imaging binaries in PACS/VNA; idempotent message ingestion with dead-letter reconciliation.
