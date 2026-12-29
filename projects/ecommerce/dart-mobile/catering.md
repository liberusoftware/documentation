# Ecommerce: Catering — Dart mobile

**Matching domain module:** `ecommerce-catering`<br>
**Host skeleton:** [`project-ecommerce-dart-mobile`](https://github.com/liberusoftware/project-ecommerce-dart-mobile) ([wayfinder](../../wayfinders/dart-mobile.md) · [runbook](../../../guides/presentation/DART.md))<br>
**Shared API backend:** [`project-ecommerce-laravel-api`](https://github.com/liberusoftware/project-ecommerce-laravel-api) ([backend guide](../../../guides/LARAVEL-API-BACKENDS.md))

## Delivery boundary

Maintain a distinct host for the Dart mobile repository using Flutter widgets and typed API contracts. Support safe areas, touch, platform back navigation, deep-link validation and secure token storage. Do not assume the separate Flutter mobile host is the same release artifact.

## Feature and mobile surface matrix

| Feature / aspect | Dart mobile (`iOS` / `Android`) implementation contract |
| --- | --- |
| **Meals and ingredient composition** | Staff-only mobile maintenance cards with unit/yield validation; customer views show only approved meal descriptions and dietary disclosures. |
| **Recipes and preparation yields** | Restricted to authorized staff sessions; never cached or serialized in customer DTOs, local storage, or crash/error logs. |
| **Staff-managed catering packages** | Browseable package selection cards and configurable guest/quantity sheets with explicit revision tracking. |
| **Event requirements and venue context** | Native mobile date/time/IANA timezone pickers, venue details, guest counts, and dietary/service requirement inputs. |
| **Immutable menu revisions** | Display active revision badge; any quantity or meal change creates/requests a new revision rather than mutating an accepted snapshot. |
| **Reproducible quotation context** | Show currency, itemized quote snapshot, expiry timestamp, and atomic acceptance confirmation; prompt re-quote when expired or stale. |
| **Availability confirmation and order conversion** | Render availability, quote acceptance, order creation, deposit, and payment as distinct statuses; use a durable `Idempotency-Key` and online reconciliation for conversion. |

## Shared workflow and security

Use the [core lifecycle](../core/catering.md) and [approved API contract](../api/catering.md). Show event requirements (date, timezone, venue, guests, dietary/service needs), menu quantities and revision, quote currency/expiry/revision and a clear acceptance confirmation. Show availability, accepted quote, order creation and payment as separate statuses. A changed menu or stale/expired quotation requires refresh/re-quote; never optimistically claim acceptance or payment success.

Staff-only capabilities maintain meals, recipes/yields and packages and investigate pending conversion. Customer-facing DTOs, caches, exports, notifications and error messages exclude recipes, preparation instructions and ingredient costs. Scope all caches and queries by actor/Team/Store; clear private state on sign-out or account/store switch. The server rechecks every policy and transition. Disable unavailable integrations with an actionable explanation.

Provide loading, empty, validation, permission-denied, conflict, offline, unavailable-capacity, expired-quote and pending-conversion states. Retrying uses the same conversion idempotency key and reconciles with the server. Quote acceptance/order conversion requires online confirmation and must never silently replay a stale offline action.

## Completion evidence

Test customer and staff journeys, keyboard/screen-reader or native semantics, timezone/currency formatting, stale revision recovery, duplicate taps, interrupted network, privacy after account switch and absence of sensitive fields in client storage/logs. Contract tests use approved schemas and a host integration test proves quote-to-order behavior. Keep all business rules in the owning domain; templates/widgets/components only present approved projections.

<!-- layer-implementation-plan:start -->
## Source-backed domain contract and adapter status

**Domain module:** `catering`
**Host repository:** [`project-ecommerce-dart-mobile`](https://github.com/liberusoftware/project-ecommerce-dart-mobile)
**Capability module package:** `module-ecommerce-catering-dart-mobile` (`module_ecommerce_catering_dart_mobile`)
**Host source status:** Host application scaffold exists; product-specific capability implementation remains unverified.

The domain evidence below is observed in the pinned Laravel/PHP source mapping. It defines the behavior the adapter must preserve; it does not claim that this Rust, Go or Dart adapter already implements that behavior.

### Declared capability scope

- **Meals and ingredient composition**
- **Recipes and preparation yields**
- **Staff-managed catering packages**
- **Event requirements and venue context**
- **Immutable menu revisions**
- **Reproducible quotation context**
- **Availability confirmation and order conversion**

### Adapter boundary

iOS/Android native client; consume typed API contracts and keep secure storage, lifecycle, permissions, deep links and offline recovery in the mobile host.

Do not infer routes, DTO fields, database tables, screens or state transitions from the capability label. Derive transport fields from the versioned API schema and map only to observed domain actions, queries, policies and invariants. Where the source mapping has no evidence, record a proposed design separately and label it as proposed.

### Required implementation and verification evidence

- Pin the host and capability-module repository commit SHAs and list concrete source entry points.
- Record request/response DTOs, validation, authorization, tenant context, idempotency, concurrency and error mappings.
- Link capability-specific handlers/screens, repositories/services and tests; a manifest, registration constant or generated README is not implementation evidence.
- Demonstrate contract, authorization, tenant-isolation, failure/retry, migration and end-to-end tests, with successful build/test logs.
- Document configuration, secrets, observability, deployment, rollback and supported platform/runtime versions.

### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.
<!-- layer-implementation-plan:end -->
