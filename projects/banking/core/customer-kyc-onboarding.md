# Liberu Banking Core: Customer Identity, KYC/KYB & Onboarding

- **Package identifier:** `module-banking-customer-kyc-onboarding`
- **Category:** Identity & Onboarding
- **Feature spec:** [features/customer-kyc-onboarding.md](../features/customer-kyc-onboarding.md)

## Domain & Persistence Contract
- **Owns:** Personal & business customer profiles, tiered KYC/KYB verification workflows, document & liveness provider hooks, sanctions/PEP screening adapters, and jurisdiction eligibility flags.
- **Entities / Tables:** `banking_customers, kyc_verifications, kyb_entities, beneficial_owners, screening_checks, jurisdiction_profiles` (PostgreSQL, ULID/UUIDv7 PKs, `team_id` / `tenant_id` indexed first, integer minor/atomic units `i64`/`int64` + `ISO-4217`/asset code, optimistic `version`).
- **Actions & Queries:** Explicit transactional command actions with post-commit outbox events; cursor-paginated queries; `Idempotency-Key` on all financial mutations.
- **Invariants & Contracts:** Extends `identity-core` and `organizations-teams`; emits `CustomerVerified` / `KycStatusChanged` outbox events. No fiat/crypto/shares account activation without verified KYC/KYB tier; PII encrypted at rest; provider-agnostic adapter interfaces.
- **Authorization:** Server-side RBAC + tenant/customer-scope policies; cross-tenant lookups return `404`.
