# Liberu Health Feature: Clinical Documents & Attachments

- **Product family:** Shared Foundation
- **Domain ownership:** Structured clinical documents, letters, PDF/CDA generation, scanned attachments, and encrypted object-storage metadata.
- **Canonical entities:** `clinical_documents, document_versions, document_templates, attachment_metadata`
- **API & FHIR boundary:** `/api/v1/healthcare/documents` · FHIR: `DocumentReference, Binary`

## Clinical & Operational Safety Controls
Encrypted object storage; virus/MIME scanning on upload; signed-document immutability and access-controlled downloads.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/clinical-documents.md) · [API & FHIR](../api/clinical-documents.md) · [Filament](../filament/clinical-documents.md) · [Livewire](../livewire/clinical-documents.md) · [Inertia React](../react/clinical-documents.md) · [Inertia Vue](../vue/clinical-documents.md) · [Laravel Rust](../laravel-rust/clinical-documents.md) · [Laravel Go](../laravel-go/clinical-documents.md) · [Next.js](../nextjs/clinical-documents.md) · [Nuxt](../nuxt/clinical-documents.md) · [React Native](../react-native/clinical-documents.md) · [Flutter & Dart](../flutter/clinical-documents.md)
