# Liberu Health Feature: Tenancy, Organisations & Locations

- **Product family:** Shared Foundation
- **Domain ownership:** Platform tenants, provider organisations, legal entities, hospital sites, clinics, departments, wards, rooms, beds, and care teams.
- **Canonical entities:** `tenants, organisations, sites, departments, locations, care_teams, memberships`
- **API & FHIR boundary:** `/api/v1/healthcare/organisations` · FHIR: `Organization, Location, CareTeam`

## Clinical & Operational Safety Controls
Fail-closed server-side tenant/site context resolution; PostgreSQL RLS defense-in-depth; cross-tenant lookups return 404.

## Layer Specifications
- [Core domain](../core/tenancy-organisations.md) · [API & FHIR](../api/tenancy-organisations.md) · [Filament](../filament/tenancy-organisations.md) · [Livewire](../livewire/tenancy-organisations.md) · [Inertia React](../react/tenancy-organisations.md) · [Inertia Vue](../vue/tenancy-organisations.md) · [Laravel Rust](../laravel-rust/tenancy-organisations.md) · [Laravel Go](../laravel-go/tenancy-organisations.md) · [Next.js](../nextjs/tenancy-organisations.md) · [Nuxt](../nuxt/tenancy-organisations.md) · [React Native](../react-native/tenancy-organisations.md) · [Flutter & Dart](../flutter/tenancy-organisations.md)
