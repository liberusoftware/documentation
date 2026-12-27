# Liberu Health API: Clinical Documents & Attachments

- **Package identifier:** `module-healthcare-clinical-documents-api`
- **Route namespace:** `/api/v1/healthcare/documents`
- **FHIR R4 / Exchange:** `DocumentReference, Binary`
- **Core domain:** [core/clinical-documents.md](../core/clinical-documents.md)

## HTTP & Interoperability Contract
- **OpenAPI 3.1:** Explicit `snake_case` request/response DTOs (never serialize ORM models), RFC 9457 Problem Details, cursor pagination, `Idempotency-Key`, `ETag`/`If-Match`, `X-Correlation-ID`, and IETF `RateLimit` headers.
- **Auth & Tenancy:** OAuth2/OIDC / Sanctum with scoped tokens; server-resolved tenant/organisation/site context.
- **Safety & Audit:** Encrypted object storage; virus/MIME scanning on upload; signed-document immutability and access-controlled downloads.
