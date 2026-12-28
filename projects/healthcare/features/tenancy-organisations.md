# Liberu Health Feature: Tenancy, Organisations & Locations

- **Product family:** Shared Foundation
- **Domain ownership:** Platform tenants, provider organisations, legal entities, hospital sites, clinics, departments, wards, rooms, beds, and care teams.
- **Canonical entities:** `tenants, organisations, sites, departments, locations, care_teams, memberships`
- **API & FHIR boundary:** `/api/v1/healthcare/organisations` · FHIR: `Organization, Location, CareTeam`

## Clinical & Operational Safety Controls
Fail-closed server-side tenant/site context resolution; PostgreSQL RLS defense-in-depth; cross-tenant lookups return 404.

## Workflow, Persistence & Verification Gates
- **Tenancy & Context:** Server-resolved `tenant_id`, `organisation_id`, and `site_id` with PostgreSQL Row-Level Security (RLS); cross-tenant lookups return `404`.
- **Clinical Time & Concurrency:** Dual UTC `created_at`/`updated_at` and explicit clinical `effective_at`; optimistic `version` / `ETag` + `If-Match` prevents silent overwrites.
- **PHI & Audit:** Zero PHI in URLs, analytics, crash logs, or general event buses; immutable provenance/audit trail for clinical writes and break-glass access.

## Layer Specifications
- [Core domain](../core/tenancy-organisations.md) · [API & FHIR](../api/tenancy-organisations.md) · [Filament](../filament/tenancy-organisations.md) · [Livewire](../livewire/tenancy-organisations.md) · [Inertia React](../react/tenancy-organisations.md) · [Inertia Vue](../vue/tenancy-organisations.md) · [Laravel Rust](../laravel-rust/tenancy-organisations.md) · [Laravel Go](../laravel-go/tenancy-organisations.md) · [Next.js](../nextjs/tenancy-organisations.md) · [Nuxt](../nuxt/tenancy-organisations.md) · [React Native](../react-native/tenancy-organisations.md) · [Flutter & Dart](../flutter/tenancy-organisations.md)
