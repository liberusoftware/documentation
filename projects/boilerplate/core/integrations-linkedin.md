# Boilerplate: Integrations LinkedIn Core Module

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#integrations-linkedin). Extracted package reference: [`liberusoftware/integrations-linkedin`](../../../modules/source/liberusoftware--integrations-linkedin.md) (outside the earlier pinned repository snapshot; confirm manifest before adopting). Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Package identifier:** `liberusoftware/integrations-linkedin` (`module-integrations-linkedin`)
**Foundation specification:** [BOILERPLATE.md](../BOILERPLATE.md)
**Capability:** LinkedIn organic publishing and LinkedIn Ads integration services extending liberusoftware/integrations.

## Ownership and boundaries

This package is the authoritative, independently installable implementation of **Integrations LinkedIn**.

- Owns its domain services, models, actions, middleware, controllers, and provider-specific configuration.
- Exposes explicit public contracts and never depends on host `App\` domain logic.
- Integrates with `liberusoftware/integrations` contracts (`IntegrationAdapter`, `CalendarService`, `SsrfGuard`, etc.) and shared foundation modules (`organizations-teams`, `roles-permissions`, `tenancy`) through public boundaries.
- Keeps credentials encrypted/config-backed and redacts sensitive tokens from logs and responses.

## Key entry points and persistence

| Source file | Public API |
| --- | --- |
| `src/IntegrationsLinkedinServiceProvider.php` | `public function register(): void` |
| `src/Services/LinkedInAdsService.php` | `public function __construct(protected AdvertisingAccount $account)`<br>`public function getCampaigns()`<br>`public function createAndSchedulePost($organizationId, array $postData)` |
| `src/Services/LinkedInService.php` | `public function getProfile(ConnectedAccount $account)`<br>`public function sharePost(ConnectedAccount $account, $content)`<br>`public function getAllConnectedAccounts()`<br>`public function getPrimaryAccount()` |

**Migrations:**
- None (stateless adapter or reuses parent module persistence).

## Verification and consumer contract

- Verified with Pest 5 targeting 100% line coverage across `src/`.
- Consumers install `liberusoftware/integrations-linkedin` via Composer and enable `integrations-linkedin` via Module Manager without copying source.
- See [DDD patterns](../../../standards/DOMAIN-DRIVEN-DESIGN-PATTERNS.md), [API standards](../../../architecture/API.md), and [testing standards](../../../standards/TESTING.md).

<!-- core-implementation-plan:start -->
## Module-specific implementation evidence

This section records observed source evidence. Proposed behavior must be explicitly marked as proposed; do not infer schemas, actions, queries, events or transitions from a feature label.

Shared DDD, Laravel, security, tenancy, testing and release requirements live in [module architecture](../../../architecture/MODULES.md) and the [engineering standards](../../../standards/README.md); this file records only capability-specific evidence.

### Declared capability scope

- **Integrations LinkedIn**
### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.

### Consuming adapter specifications

- [HTTP API contract](../api/integrations-linkedin.md) · [Filament 5](../filament/integrations-linkedin.md) · [Livewire 4](../livewire/integrations-linkedin.md) · [React + Inertia](../react/integrations-linkedin.md) · [Vue + Inertia](../vue/integrations-linkedin.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/integrations-linkedin.md) · [Next.js](../nextjs/integrations-linkedin.md) · [React Native](../react-native/integrations-linkedin.md) · [Flutter & Dart](../flutter/integrations-linkedin.md)
<!-- core-implementation-plan:end -->
