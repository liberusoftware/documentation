# Liberu Banking Feature: Multi-Brand Tenancy, Licensing Boundary & Audit

- **Category:** Governance
- **Domain ownership:** White-label/multi-brand fintech tenancy, jurisdiction feature-flag matrix, configurable regulatory & licensing disclaimers, and hash-chained immutable audit logs.
- **Canonical entities:** `banking_tenants, jurisdiction_configs, regulatory_disclaimers, immutable_audit_logs, feature_gates`
- **API boundary:** `/api/v1/banking/governance`
- **Contracts & invariants:** Wraps `audit` and `organizations-teams` with banking-grade tamper-evident hash chaining. `team_id` / `tenant_id` indexed first on every table; cross-tenant lookups return `404`; append-only audit log.

## Layer Specifications
- [Core](../core/platform-tenancy-audit.md) · [API](../api/platform-tenancy-audit.md) · [Filament](../filament/platform-tenancy-audit.md) · [Livewire](../livewire/platform-tenancy-audit.md) · [Inertia React](../react/platform-tenancy-audit.md) · [Inertia Vue](../vue/platform-tenancy-audit.md) · [Laravel Rust](../laravel-rust/platform-tenancy-audit.md) · [Laravel Go](../laravel-go/platform-tenancy-audit.md) · [Next.js](../nextjs/platform-tenancy-audit.md) · [Nuxt](../nuxt/platform-tenancy-audit.md) · [React Native](../react-native/platform-tenancy-audit.md) · [Flutter & Dart](../flutter/platform-tenancy-audit.md)
