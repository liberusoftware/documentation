# Ecommerce: Abandoned Checkout Core Module

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#abandoned-checkout). Implementation also lives in the [application tree](../SOURCE-APPLICATION.md); preserve this documented module. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

## Package contract

**Design package identifier:** `module-ecommerce-abandoned-checkout`
**Domain specification:** [Abandoned Checkout](../features/abandoned-checkout.md)
**Target:** Laravel 13, PHP 8.5, Composer 2, Pest 5

This package is the authoritative, provider-neutral implementation of Abandoned Checkout. It owns domain behavior and data; optional API, Filament, Livewire, React, Vue, and Nuxt packages translate its public contracts for their surfaces.

## Capability-specific domain design

**Evidence status:** The indexed source scan did not match dedicated implementation files for this module spelling. The following is a proposed design to validate against the Ecommerce application tree before implementation; it is not a claim about deployed tables or existing runtime behavior.

### Lifecycle and invariants

A checkout recovery candidate is created only when a checkout has a stable customer/session reference and a recoverable cart snapshot. Suggested states are `eligible`, `suppressed`, `scheduled`, `sent`, `converted`, `expired` and `cancelled`. State changes must be timestamped and attributable. A converted, expired or cancelled candidate cannot be scheduled again without a new eligibility decision. Consent withdrawal and suppression rules take precedence over reminder scheduling.

### Proposed persistence boundary

| Record | Proposed fields | Integrity requirements |
| --- | --- | --- |
| `abandoned_checkouts` | id, tenant_id, cart_id, customer_id nullable, session_fingerprint, currency, subtotal_minor, expires_at, state, version, created_at, updated_at | Unique tenant/cart or tenant/session identity; no raw payment credentials; tenant-scoped foreign keys and indexes for due-state scans. |
| `checkout_recovery_attempts` | id, abandoned_checkout_id, channel, template_version, scheduled_at, attempted_at nullable, provider_reference nullable, status, failure_code nullable | One idempotent attempt per checkout/channel/schedule window; redact provider payloads. |
| `checkout_suppressions` | id, tenant_id, subject_key, reason, source, effective_at, expires_at nullable | Enforce active suppression before any dispatch; retain consent/source evidence. |
| `checkout_attributions` | id, abandoned_checkout_id, recovery_attempt_id, order_id nullable, attributed_minor nullable, currency, attribution_rule_version | Unique conversion attribution per declared rule/window; immutable rule version. |

The names and columns above are design proposals only. Confirm the application's actual cart/order ownership, privacy retention and currency conventions before creating migrations.

### Commands, queries and events

| Contract | Responsibility | Transaction/retry rule |
| --- | --- | --- |
| `CaptureAbandonedCheckout` | Snapshot eligible checkout metadata after inactivity/abandonment criteria are met | Idempotent by tenant + cart/session + eligibility window. |
| `ScheduleRecoveryAttempt` | Check consent, suppression, expiry and channel eligibility before scheduling | Persist attempt and outbox record atomically. |
| `RecordRecoveryDelivery` | Record provider accepted/delivered/failed response | Deduplicate by provider reference and attempt ID. |
| `SuppressCheckoutRecovery` | Apply unsubscribe, consent withdrawal or operator suppression | Cancel unsent work in the same tenant scope. |
| `AttributeRecoveredOrder` | Associate a qualifying order with a recovery attempt | Use an explicit attribution window and versioned rule. |
| `ListRecoverableCheckouts` | Return authorized operational projection | Tenant-scoped pagination; never expose session fingerprints or private contact data by default. |

Proposed events: `CheckoutRecoveryEligible`, `CheckoutRecoveryScheduled`, `CheckoutRecoveryDispatched`, `CheckoutRecoverySuppressed`, and `CheckoutRecoveryConverted`. Publish after the owning transaction through the outbox; consumers must be idempotent.

### Security, privacy and retention

Do not persist card numbers, CVV, payment tokens or full checkout URLs. Store only the minimum customer/session reference needed for recovery and apply tenant-specific retention and deletion rules. Recovery URLs must be random, single-purpose, short-lived, revocable and excluded from logs/analytics. Re-check consent and suppression immediately before dispatch, not only at scheduling time.

### Acceptance evidence

Before calling this implemented, verify actual source ownership, schema constraints, consent semantics, dispatch provider contracts, idempotent retries, conversion attribution, tenant isolation, deletion/retention, and reconciliation of provider timeouts. Link concrete migrations, actions, policies, routes and tests when discovered.

<!-- core-implementation-plan:start -->
## Module features, domain aspects, and source architecture

### Feature and domain aspect implementation matrix

| Feature / aspect | Domain model & invariant ownership | Application action, query, persistence & event contract |
| --- | --- | --- |
| Concern | Abandoned-checkout-specific design decision |
| --- | --- |
| Eligibility | A checkout enters the candidate workflow only after the configured inactivity window and eligibility checks pass. |
| Consent | Consent and suppression are evaluated at capture, schedule and dispatch; the dispatch-time check is authoritative. |
| Recovery token | Opaque, random, short-lived, single-purpose and revocable; never log or expose the raw token in analytics. |
| Conversion | Attribute an order only within a declared window and versioned rule; prevent duplicate attribution. |
| Expiry | Expired candidates and recovery tokens are not dispatchable; retain only records required by approved retention policy. |

### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.

### Consuming adapter specifications

- [HTTP API contract](../api/abandoned-checkout.md) · [Filament 5](../filament/abandoned-checkout.md) · [Livewire 4](../livewire/abandoned-checkout.md) · [React + Inertia](../react/abandoned-checkout.md) · [Vue + Inertia](../vue/abandoned-checkout.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/abandoned-checkout.md) · [Next.js](../nextjs/abandoned-checkout.md) · [React Native](../react-native/abandoned-checkout.md) · [Flutter & Dart](../flutter/abandoned-checkout.md)
<!-- core-implementation-plan:end -->
