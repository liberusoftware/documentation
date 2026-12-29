# Boilerplate: Integrations Microsoft Core Module

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#integrations-microsoft). Extracted package reference: [`liberusoftware/integrations-microsoft`](../../../modules/source/liberusoftware--integrations-microsoft.md) (outside the earlier pinned repository snapshot; confirm manifest before adopting). Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Package identifier:** `liberusoftware/integrations-microsoft` (`module-integrations-microsoft`)
**Foundation specification:** [BOILERPLATE.md](../BOILERPLATE.md)
**Capability:** Microsoft Graph Outlook Mail and Outlook Calendar integration services extending liberusoftware/integrations.

## Ownership and boundaries

This package is the authoritative, independently installable implementation of **Integrations Microsoft**.

- Owns its domain services, models, actions, middleware, controllers, and provider-specific configuration.
- Exposes explicit public contracts and never depends on host `App\` domain logic.
- Integrates with `liberusoftware/integrations` contracts (`IntegrationAdapter`, `CalendarService`, `SsrfGuard`, etc.) and shared foundation modules (`organizations-teams`, `roles-permissions`, `tenancy`) through public boundaries.
- Keeps credentials encrypted/config-backed and redacts sensitive tokens from logs and responses.

## Key entry points and persistence

| Source file | Public API |
| --- | --- |
| `src/IntegrationsMicrosoftServiceProvider.php` | `public function register(): void` |
| `src/Services/OutlookCalendarService.php` | `public function __construct()`<br>`public function createEvent(Task $task): void`<br>`public function updateEvent(Task $task): void`<br>`public function deleteEvent(Task $task): void`<br>`public function fetchEvents(array $params = []): array`<br>`public function syncEvents(array $events): void` |
| `src/Services/OutlookService.php` | `public function __construct()`<br>`public function getUnreadMessages(OAuthConfiguration $config): Collection`<br>`public function getMessage($messageId, OAuthConfiguration $config)`<br>`public function sendReply($messageId, $content, OAuthConfiguration $config)`<br>`public function sendMessage($to, $subject, $content, OAuthConfiguration $config)` |

**Migrations:**
- None (stateless adapter or reuses parent module persistence).

## Verification and consumer contract

- Verified with Pest 5 targeting 100% line coverage across `src/`.
- Consumers install `liberusoftware/integrations-microsoft` via Composer and enable `integrations-microsoft` via Module Manager without copying source.
- See [DDD patterns](../../../standards/DOMAIN-DRIVEN-DESIGN-PATTERNS.md), [API standards](../../../architecture/API.md), and [testing standards](../../../standards/TESTING.md).

<!-- core-implementation-plan:start -->
## Module-specific implementation evidence

This section records observed source evidence. Proposed behavior must be explicitly marked as proposed; do not infer schemas, actions, queries, events or transitions from a feature label.

Shared DDD, Laravel, security, tenancy, testing and release requirements live in [module architecture](../../../architecture/MODULES.md) and the [engineering standards](../../../standards/README.md); this file records only capability-specific evidence.

### Declared capability scope

- **Integrations Microsoft**
### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.

### Consuming adapter specifications

- [HTTP API contract](../api/integrations-microsoft.md) · [Filament 5](../filament/integrations-microsoft.md) · [Livewire 4](../livewire/integrations-microsoft.md) · [React + Inertia](../react/integrations-microsoft.md) · [Vue + Inertia](../vue/integrations-microsoft.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/integrations-microsoft.md) · [Next.js](../nextjs/integrations-microsoft.md) · [React Native](../react-native/integrations-microsoft.md) · [Flutter & Dart](../flutter/integrations-microsoft.md)
<!-- core-implementation-plan:end -->
