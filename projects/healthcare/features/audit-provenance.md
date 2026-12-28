# Liberu Health Feature: Audit, Provenance & Record Signing

- **Product family:** Shared Foundation
- **Domain ownership:** Append-only tamper-evident clinical audit log, record provenance, digital signatures, version history, and amendment reasons.
- **Canonical entities:** `audit_events, provenance_records, record_signatures, amendment_history, retention_policies`
- **API & FHIR boundary:** `/api/v1/healthcare/audit` · FHIR: `Provenance, AuditEvent`

## Clinical & Operational Safety Controls
Signed clinical records are immutable; corrections create versioned superseding records with author, timestamp, and reason; no PHI in ordinary logs.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/audit-provenance.md) · [API & FHIR](../api/audit-provenance.md) · [Filament](../filament/audit-provenance.md) · [Livewire](../livewire/audit-provenance.md) · [Inertia React](../react/audit-provenance.md) · [Inertia Vue](../vue/audit-provenance.md) · [Laravel Rust](../laravel-rust/audit-provenance.md) · [Laravel Go](../laravel-go/audit-provenance.md) · [Next.js](../nextjs/audit-provenance.md) · [Nuxt](../nuxt/audit-provenance.md) · [React Native](../react-native/audit-provenance.md) · [Flutter & Dart](../flutter/audit-provenance.md)
