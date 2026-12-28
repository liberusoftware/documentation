# Liberu Banking Feature: Customer Identity, KYC/KYB & Onboarding

- **Category:** Identity & Onboarding
- **Domain ownership:** Personal & business customer profiles, tiered KYC/KYB verification workflows, document & liveness provider hooks, sanctions/PEP screening adapters, and jurisdiction eligibility flags.
- **Canonical entities:** `banking_customers, kyc_verifications, kyb_entities, beneficial_owners, screening_checks, jurisdiction_profiles`
- **API boundary:** `/api/v1/banking/onboarding`

## Workflow & State Machine
- **Lifecycle states:** `unverified -> documents_submitted -> provider_pending -> manual_review -> verified | rejected | restricted`
- **Domain events:** `CustomerOnboardingStarted`, `KycVerificationCompleted`, `KycTierUpgraded`, `SanctionsMatchFlagged`
- **Core invariants:** No fiat, crypto, or brokerage account activation without verified KYC/KYB tier; PII encrypted at rest; provider-agnostic adapter interfaces; production operators supply licensed KYC/AML providers.

## Acceptance & Verification Gates
- All monetary/asset values use `int64` minor or fixed-scale atomic units (zero floats).
- Every mutation requires `Idempotency-Key`, server-side authorization, and `team_id` scoping.
- Cross-tenant resource access returns `404` without leaking existence.

## Layer Specifications
- [Core](../core/customer-kyc-onboarding.md) · [API](../api/customer-kyc-onboarding.md) · [Filament](../filament/customer-kyc-onboarding.md) · [Livewire](../livewire/customer-kyc-onboarding.md) · [Inertia React](../react/customer-kyc-onboarding.md) · [Inertia Vue](../vue/customer-kyc-onboarding.md) · [Laravel Rust](../laravel-rust/customer-kyc-onboarding.md) · [Laravel Go](../laravel-go/customer-kyc-onboarding.md) · [Next.js](../nextjs/customer-kyc-onboarding.md) · [Nuxt](../nuxt/customer-kyc-onboarding.md) · [React Native](../react-native/customer-kyc-onboarding.md) · [Flutter & Dart](../flutter/customer-kyc-onboarding.md)
