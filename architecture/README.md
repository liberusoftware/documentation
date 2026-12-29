# Architecture decisions and boundaries

This folder records Liberu’s ecosystem architecture: ownership, package boundaries, application composition, APIs, tenancy, repositories, security, and cross-product decisions. Reusable implementation and coding rules live in [standards/](../standards/). For solution selection, see [TECHNOLOGIES.md](../TECHNOLOGIES.md) and [GETTING-STARTED.md](../GETTING-STARTED.md).

## Core architecture

- [Adoption profiles](ADOPTION.md) — progressive deployment and operating choices for personal users, SMEs, and enterprise organizations.
- [Modules](MODULES.md) — package boundaries, dependencies, lifecycle, and composition.\n- [Ecosystem foundation and module unification plan](ECOSYSTEM-FOUNDATION-UNIFICATION-PLAN.md) — portfolio-wide product ownership assessment, duplication evidence, canonical foundation profiles, shared capability candidates and phased consolidation programme.
- [API](API.md) — full wire-level contracts, OpenAPI 3.1, RFC 9457 Problem Details, authentication, tenancy, idempotency, concurrency, webhooks, and versioning.
- [Presentation and package boundaries](PRESENTATION.md) — choose a runtime or layer (including Laravel Rust and Laravel Go), share UI/contracts, and preserve transport and domain ownership.
- [Repositories](REPOSITORIES.md) — repository ownership and README expectations.
- [Tenancy](TENANCY.md) · [Teams](TEAMS.md) · [Policy](POLICY.md) — context and authorization boundaries.
- [Settings](SETTINGS.md) · [Jetstream](JETSTREAM.md) · [Socialstream](SOCIALSTREAM.md) · [Passkeys and WebAuthn](PASSKEYS.md) — shared application capabilities.
- [Affiliate Management and Referral Contracts](AFFILIATES.md) — extensible affiliate programs, referral attribution, commission calculation, and cross-repository conversion contracts (`liberusoftware/affiliate-contracts` and `liberusoftware/affiliate-core`).
- [Unified Merchant Payment Architecture](PAYMENTS.md) — contract-based payment orchestration (`liberusoftware/payment-contracts` and `liberusoftware/payment-core`) and replaceable merchant gateway adapters (`payment-stripe`, `payment-paypal`, `payment-paddle`, `payment-adyen`, `payment-mollie`, `payment-square`, `payment-gocardless`).
- [Security](SECURITY.md) · [Installation](../INSTALL.md) — security policy and environment setup.
- [Mobile](MOBILE.md) — mobile application boundaries, offline behavior, device security, and release architecture.

## Source inventory, reuse, and governance

- [Source module inventory](SOURCE-INVENTORY.md) — commit-pinned manifests, project coverage, and repeated package identities.
- [Observed implementation references](../modules/source/README.md) and [design-to-source mappings](source-design-mapping.json) — bridge package manifests and module plans.
- [Shared module reuse](SHARED-MODULES.md), [source comparison](SHARED-MODULE-COMPARISON.md), and [shared-package adoption profiles](shared-adoption/README.md) — ownership, drift evidence, and 44 package-specific transition reviews.
- [Documentation objective audit](DOCUMENTATION-AUDIT.md) and [documentation work record](DOCUMENTATION-WORK.md) — requirement coverage, semantic/source review, and reproducible validation.
- [Documentation/source synchronization](../guides/DOCUMENTATION-MAINTENANCE.md), [module repository maintenance](../guides/MODULE-REPOSITORIES.md), and [package publishing](../guides/PACKAGE-PUBLISHING.md).
- [Security issue handling](../guides/SECURITY-ISSUES.md) and [audit procedures](../guides/SECURITY-AUDITS.md) — response, dependency/source checks, and evidence.
