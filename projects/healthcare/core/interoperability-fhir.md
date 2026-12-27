# Liberu Health Core: Interoperability (FHIR R4, HL7 v2, DICOM)

- **Package identifier:** `module-healthcare-interoperability-fhir`
- **Product family:** Shared Foundation
- **Feature specification:** [features/interoperability-fhir.md](../features/interoperability-fhir.md)

## Domain & Persistence Contract
- **Owns:** External protocol adapters for FHIR R4/UK Core, HL7 v2 messaging, DICOM/PACS imaging references, and reconciliation.
- **Tables / entities:** `fhir_mappings, hl7_messages, hl7_acks, dicom_studies, integration_dead_letters` (PostgreSQL, UUIDv7 PKs, `tenant_id` / `organisation_id` scoped, UTC + explicit clinical effective time, optimistic `version` column).
- **Actions & Queries:** Explicit transactional command actions and cursor-paginated read projections; post-commit transactional outbox events carrying protected references (no PHI on general buses).
- **Authorization:** Server-side RBAC + ABAC policy checks (`tenant_id`, `organisation_id`, `site_id`, care relationship, purpose, consent/legal basis). Cross-tenant lookups return `404`.
- **Safety & Audit:** Pin UK Core profiles; store imaging binaries in PACS/VNA; idempotent message ingestion with dead-letter reconciliation.
