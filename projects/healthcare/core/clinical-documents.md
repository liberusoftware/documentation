# Liberu Health Core: Clinical Documents & Attachments

- **Package identifier:** `module-healthcare-clinical-documents`
- **Product family:** Shared Foundation
- **Feature specification:** [features/clinical-documents.md](../features/clinical-documents.md)

## Domain & Persistence Contract
- **Owns:** Structured clinical documents, letters, PDF/CDA generation, scanned attachments, and encrypted object-storage metadata.
- **Tables / entities:** `clinical_documents, document_versions, document_templates, attachment_metadata` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Encrypted object storage; virus/MIME scanning on upload; signed-document immutability and access-controlled downloads.
