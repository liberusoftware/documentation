# Boilerplate: Integrations Twilio Core Module

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#integrations-twilio). Extracted package reference: [`liberusoftware/integrations-twilio`](../../../modules/source/liberusoftware--integrations-twilio.md) (outside the earlier pinned repository snapshot; confirm manifest before adopting). Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Package identifier:** `liberusoftware/integrations-twilio` (`module-integrations-twilio`)
**Foundation specification:** [BOILERPLATE.md](../BOILERPLATE.md)
**Capability:** Twilio voice, SMS, OAuth provider, request signature verification middleware, call settings model, and Filament resource extending liberusoftware/integrations.

## Ownership and boundaries

This package is the authoritative, independently installable implementation of **Integrations Twilio**.

- Owns its domain services, models, actions, middleware, controllers, and provider-specific configuration.
- Exposes explicit public contracts and never depends on host `App\` domain logic.
- Integrates with `liberusoftware/integrations` contracts (`IntegrationAdapter`, `CalendarService`, `SsrfGuard`, etc.) and shared foundation modules (`organizations-teams`, `roles-permissions`, `tenancy`) through public boundaries.
- Keeps credentials encrypted/config-backed and redacts sensitive tokens from logs and responses.

## Key entry points and persistence

| Source file | Public API |
| --- | --- |
| `src/Filament/App/Resources/CallSettingResource.php` | `public function form(Schema $schema): Schema`<br>`public function table(Table $table): Table`<br>`public function getRelations(): array`<br>`public function getPages(): array` |
| `src/Http/Controllers/TwilioController.php` | `public function __construct(protected TwilioService $twilioService)`<br>`public function initiateCall(Request $request)`<br>`public function handleOutboundCall(Request $request)`<br>`public function handleInboundCall(Request $request)`<br>`public function handleRecordingCallback(Request $request): ResponseFactory|Response`<br>`public function startRecording(Request $request)`<br>`public function stopRecording(Request $request)` |
| `src/Http/Middleware/VerifyTwilioRequest.php` | `public function handle(Request $request, Closure $next): Response` |
| `src/IntegrationsTwilioServiceProvider.php` | `public function register(): void` |
| `src/Services/TwilioService.php` | `public function __construct()`<br>`public function setClient($client): void`<br>`public function sendSMS(string $to, string $message): bool`<br>`public function makeCall(string $to, string $url): bool`<br>`public function getCallLogs(array $filters = []): array`<br>`public function getCallDetails(string $callSid)`<br>`public function initiateCall(string $to)`<br>`public function startCallRecording(string $callSid)` |

**Migrations:**
- None (stateless adapter or reuses parent module persistence).

## Verification and consumer contract

- Verified with Pest 5 targeting 100% line coverage across `src/`.
- Consumers install `liberusoftware/integrations-twilio` via Composer and enable `integrations-twilio` via Module Manager without copying source.
- See [DDD patterns](../../../standards/DOMAIN-DRIVEN-DESIGN-PATTERNS.md), [API standards](../../../architecture/API.md), and [testing standards](../../../standards/TESTING.md).

<!-- core-implementation-plan:start -->
## Module features, domain aspects, and source architecture

### Feature and domain aspect implementation matrix

| Feature / aspect | Domain model & invariant ownership | Application action, query, persistence & event contract |
| --- | --- | --- |
| **Integrations Twilio** | Model `integrations twilio` with explicit value objects, state transitions, and invariant guards inside the domain boundary. | Provide a dedicated application action/query, enforce policy and tenant context, persist inside module-owned tables, and publish post-commit events. |

### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.

### Consuming adapter specifications

- [HTTP API contract](../api/integrations-twilio.md) · [Filament 5](../filament/integrations-twilio.md) · [Livewire 4](../livewire/integrations-twilio.md) · [React + Inertia](../react/integrations-twilio.md) · [Vue + Inertia](../vue/integrations-twilio.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/integrations-twilio.md) · [Next.js](../nextjs/integrations-twilio.md) · [React Native](../react-native/integrations-twilio.md) · [Flutter & Dart](../flutter/integrations-twilio.md)
<!-- core-implementation-plan:end -->
