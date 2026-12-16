# Boilerplate: Tenancy Core Module

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#tenancy). Extracted package reference: [`liberusoftware/tenancy`](../../../modules/source/liberusoftware--tenancy.md) (outside the earlier pinned repository snapshot; confirm manifest before adopting). Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Package identifier:** `liberusoftware/tenancy` (`module-tenancy`)
**Foundation specification:** [BOILERPLATE.md](../BOILERPLATE.md)
**Capability:** Shared Filament and Jetstream team tenancy with scoped runtime context, Eloquent isolation, queue context propagation, and Spatie permission team synchronization.

## Ownership and boundaries

This package is the authoritative, independently installable implementation of **Tenancy**.

- Owns `TenantContext`, `BelongsToTeam` / `IsTenantModel` scoping concerns, HTTP request/permission context middleware, and queue context restoration middleware (`TenantAware` / `RestoreTenantContext`).
- Exposes explicit public contracts and never depends on host `App\` domain logic.
- Integrates with Jetstream teams (`organizations-teams`), `roles-permissions` (Spatie Permission v8 team-scoped RBAC), and optional Filament panel tenancy bridges while keeping core scoping usable without UI frameworks.
- Fails closed on missing, deleted, or unauthorized team context and always clears request/job context in `terminate()` / `finally` hooks.

## Key entry points and persistence

| Source file | Public API |
| --- | --- |
| `src/Concerns/BelongsToTeam.php` | `public function team(): BelongsTo` |
| `src/Concerns/IsTenantModel.php` | `public function scopeByTeam(Builder $query, ?int $teamId): void`<br>`public function belongsToTeam(?int $teamId): bool` |
| `src/Http/Middleware/SetPermissionsTeamContext.php` | `public function handle(Request $request, Closure $next): Response`<br>`public function terminate(Request $request, Response $response): void` |
| `src/Http/Middleware/SetTenantContext.php` | `public function handle(Request $request, Closure $next): Response`<br>`public function terminate(Request $request, Response $response): void` |
| `src/Jobs/Concerns/TenantAware.php` | `public function middleware(): array` |
| `src/Jobs/Middleware/RestoreTenantContext.php` | `public function handle(object $job, callable $next): mixed` |
| `src/Listeners/SwitchTeam.php` | `public function handle(object $event): void` |
| `src/TenancyServiceProvider.php` | `public function register(): void` |
| `src/TenantContext.php` | `public function set(?int $teamId): void`<br>`public function clear(): void`<br>`public function forUser(?Authenticatable $user): ?int`<br>`public function currentId(): ?int` |

**Migrations:**
- None (stateless adapter or reuses parent module persistence).

## Verification and consumer contract

- Verified with Pest 5 targeting 100% line coverage across `src/`.
- Consumers install `liberusoftware/tenancy` via Composer and enable `tenancy` via Module Manager without copying source.
- See [DDD patterns](../../../standards/DOMAIN-DRIVEN-DESIGN-PATTERNS.md), [API standards](../../../architecture/API.md), and [testing standards](../../../standards/TESTING.md).

<!-- core-implementation-plan:start -->
## Module features, domain aspects, and source architecture

### Feature and domain aspect implementation matrix

| Feature / aspect | Domain model & invariant ownership | Application action, query, persistence & event contract |
| --- | --- | --- |
| **Tenancy** | Model `tenancy` with explicit value objects, state transitions, and invariant guards inside the domain boundary. | Provide a dedicated application action/query, enforce policy and tenant context, persist inside module-owned tables, and publish post-commit events. |

### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.

### Consuming adapter specifications

- [HTTP API contract](../api/tenancy.md) · [Filament 5](../filament/tenancy.md) · [Livewire 4](../livewire/tenancy.md) · [React + Inertia](../react/tenancy.md) · [Vue + Inertia](../vue/tenancy.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/tenancy.md) · [Next.js](../nextjs/tenancy.md) · [React Native](../react-native/tenancy.md) · [Flutter & Dart](../flutter/tenancy.md)
<!-- core-implementation-plan:end -->
