# Liberu Health Feature: Identity & Access Governance

- **Product family:** Shared Foundation
- **Domain ownership:** Workforce & patient authentication, MFA, OIDC/OAuth2, RBAC+ABAC policy evaluation, step-up auth, and time-limited break-glass access.
- **Canonical entities:** `users, sessions, mfa_factors, abac_policies, break_glass_events, access_reviews`
- **API & FHIR boundary:** `/api/v1/healthcare/identity` · FHIR: `N/A (OIDC/OAuth2 + SMART on FHIR scopes)`

## Clinical & Operational Safety Controls
Mandatory MFA for workforce; break-glass requires explicit reason, bounded duration, immediate alert, and retrospective CSO/IG review.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/identity-access.md) · [API & FHIR](../api/identity-access.md) · [Filament](../filament/identity-access.md) · [Livewire](../livewire/identity-access.md) · [Inertia React](../react/identity-access.md) · [Inertia Vue](../vue/identity-access.md) · [Laravel Rust](../laravel-rust/identity-access.md) · [Laravel Go](../laravel-go/identity-access.md) · [Next.js](../nextjs/identity-access.md) · [Nuxt](../nuxt/identity-access.md) · [React Native](../react-native/identity-access.md) · [Flutter & Dart](../flutter/identity-access.md)
