# Boilerplate: Integrations Twitter Core Module

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#integrations-twitter). Extracted package reference: [`liberusoftware/integrations-twitter`](../../../modules/source/liberusoftware--integrations-twitter.md) (outside the earlier pinned repository snapshot; confirm manifest before adopting). Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Package identifier:** `liberusoftware/integrations-twitter` (`module-integrations-twitter`)
**Foundation specification:** [BOILERPLATE.md](../BOILERPLATE.md)
**Capability:** Twitter / X social publishing integration service extending liberusoftware/integrations.

## Ownership and boundaries

This package is the authoritative, independently installable implementation of **Integrations Twitter**.

- Owns its domain services, models, actions, middleware, controllers, and provider-specific configuration.
- Exposes explicit public contracts and never depends on host `App\` domain logic.
- Integrates with `liberusoftware/integrations` contracts (`IntegrationAdapter`, `CalendarService`, `SsrfGuard`, etc.) and shared foundation modules (`organizations-teams`, `roles-permissions`, `tenancy`) through public boundaries.
- Keeps credentials encrypted/config-backed and redacts sensitive tokens from logs and responses.

## Key entry points and persistence

| Source file | Public API |
| --- | --- |
| `src/IntegrationsTwitterServiceProvider.php` | `public function register(): void` |
| `src/Services/TwitterService.php` | `public function __construct()`<br>`public function getTimeline(ConnectedAccount $account)`<br>`public function postTweet(ConnectedAccount $account, $message)`<br>`public function getAllConnectedAccounts()`<br>`public function getPrimaryAccount()` |

**Migrations:**
- None (stateless adapter or reuses parent module persistence).

## Verification and consumer contract

- Verified with Pest 5 targeting 100% line coverage across `src/`.
- Consumers install `liberusoftware/integrations-twitter` via Composer and enable `integrations-twitter` via Module Manager without copying source.
- See [DDD patterns](../../../standards/DOMAIN-DRIVEN-DESIGN-PATTERNS.md), [API standards](../../../architecture/API.md), and [testing standards](../../../standards/TESTING.md).

<!-- core-implementation-plan:start -->
## Module features, domain aspects, and source architecture

### Feature and domain aspect implementation matrix

| Feature / aspect | Domain model & invariant ownership | Application action, query, persistence & event contract |
| --- | --- | --- |
| **Integrations Twitter** | Model `integrations twitter` with explicit value objects, state transitions, and invariant guards inside the domain boundary. | Provide a dedicated application action/query, enforce policy and tenant context, persist inside module-owned tables, and publish post-commit events. |

### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.

### Consuming adapter specifications

- [HTTP API contract](../api/integrations-twitter.md) · [Filament 5](../filament/integrations-twitter.md) · [Livewire 4](../livewire/integrations-twitter.md) · [React + Inertia](../react/integrations-twitter.md) · [Vue + Inertia](../vue/integrations-twitter.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/integrations-twitter.md) · [Next.js](../nextjs/integrations-twitter.md) · [React Native](../react-native/integrations-twitter.md) · [Flutter & Dart](../flutter/integrations-twitter.md)
<!-- core-implementation-plan:end -->
