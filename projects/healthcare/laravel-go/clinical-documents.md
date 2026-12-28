# Liberu Health Full-Stack Laravel Go: Clinical Documents & Attachments

- **Host repository:** [`project-healthcare-laravel-go`](https://github.com/liberusoftware/project-healthcare-laravel-go)
- **Authoritative specs:** [Feature](../features/clinical-documents.md) · [Core](../core/clinical-documents.md) · [API](../api/clinical-documents.md)

## Go (net/http / Chi / pgx) Specification
- **Router & Middleware:** Chi subrouter at `/api/v1/healthcare/documents` with OIDC/ABAC auth, `tenant_id` context injection, `Idempotency-Key`, and `X-Correlation-ID`.
- **Persistence (pgx/v5):** Parameterized `pgx.Tx` transactions over `clinical_documents, document_versions, document_templates, attachment_metadata` with optimistic `version` checks and post-commit outbox writes (zero PHI on general buses).
- **API/FHIR & Inertia Parity:** `encoding/json` `snake_case` DTOs matching OpenAPI 3.1 (`DocumentReference, Binary`), RFC 9457 errors, and `go test -race ./...` verification.
- **Safety:** Encrypted object storage; virus/MIME scanning on upload; signed-document immutability and access-controlled downloads.
