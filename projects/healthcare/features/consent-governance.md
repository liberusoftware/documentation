# Liberu Health Feature: Consent, Legal Basis & Disclosure

- **Product family:** Shared Foundation
- **Domain ownership:** Patient consent records, UK GDPR Article 6/9 legal bases, confidentiality flags, disclosure logs, and data-subject rights.
- **Canonical entities:** `consent_records, consent_provisions, legal_bases, disclosure_logs, erasure_requests`
- **API & FHIR boundary:** `/api/v1/healthcare/consent` · FHIR: `Consent`

## Clinical & Operational Safety Controls
Separate consent from statutory/care legal basis; enforce confidentiality flags across APIs, exports, and search.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/consent-governance.md) · [API & FHIR](../api/consent-governance.md) · [Filament](../filament/consent-governance.md) · [Livewire](../livewire/consent-governance.md) · [Inertia React](../react/consent-governance.md) · [Inertia Vue](../vue/consent-governance.md) · [Laravel Rust](../laravel-rust/consent-governance.md) · [Laravel Go](../laravel-go/consent-governance.md) · [Next.js](../nextjs/consent-governance.md) · [Nuxt](../nuxt/consent-governance.md) · [React Native](../react-native/consent-governance.md) · [Flutter & Dart](../flutter/consent-governance.md)
