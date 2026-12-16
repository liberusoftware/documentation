# Boilerplate: Users and Roles Core Module

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#users-roles). Extracted package reference: [`liberusoftware/users-roles`](../../../modules/source/liberusoftware--users-roles.md) (outside the earlier pinned repository snapshot; confirm manifest before adopting). Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Package identifier:** `liberusoftware/users-roles` (`module-users-roles`)
**Foundation specification:** [BOILERPLATE.md](../BOILERPLATE.md)
**Capability:** Shared user authenticatable base model, role lookup service, user policies, migrations, and user factories.

## Ownership and boundaries

This package is the authoritative, independently installable implementation of **Users and Roles**.

- Owns shared user authenticatable traits, `UserRoleLookup`, `UserPolicy`, migrations, and `UserFactory`.
- Exposes explicit public contracts and never depends on host `App\` domain logic.
- Integrates with shared foundation modules (`identity-core`, `organizations-teams`, `roles-permissions`, `tenancy`) through public boundaries without duplicating team membership or authentication logic.
- Enforces least-privilege authorization and redacts personal/credential data from logs and error diagnostics.

## Key entry points and persistence

| Source file | Public API |
| --- | --- |
| `src/Concerns/HasUserRoles.php` | `public function authorizationIdentifier(): int|string`<br>`public function authorizationType(): string`<br>`public function hasRoleInAnyTeam(string|array $roles): bool`<br>`public function isSuperAdmin(): bool` |
| `src/Database/Factories/UserFactory.php` | `public function modelName(): string`<br>`public function definition(): array`<br>`public function unverified(): static` |
| `src/DatabaseServiceProvider.php` | `public function boot(): void` |
| `src/Policies/UserPolicy.php` | `public function viewAny(AuthUser $authUser): bool`<br>`public function view(AuthUser $authUser): bool`<br>`public function create(AuthUser $authUser): bool`<br>`public function update(AuthUser $authUser): bool`<br>`public function delete(AuthUser $authUser): bool`<br>`public function deleteAny(AuthUser $authUser): bool`<br>`public function restore(AuthUser $authUser): bool`<br>`public function forceDelete(AuthUser $authUser): bool` |
| `src/Services/UserRoleLookup.php` | `public function hasRoleInAnyTeam(Model $user, string|array $roles): bool` |
| `src/UsersRolesServiceProvider.php` | `public function boot(): void` |

**Migrations:**
- `database/migrations/0001_01_01_000000_create_users_table.php`

## Verification and consumer contract

- Verified with Pest 5 targeting 100% line coverage across `src/`.
- Consumers install `liberusoftware/users-roles` via Composer and enable `users-roles` via Module Manager without copying source.
- See [DDD patterns](../../../standards/DOMAIN-DRIVEN-DESIGN-PATTERNS.md), [API standards](../../../architecture/API.md), and [testing standards](../../../standards/TESTING.md).

<!-- core-implementation-plan:start -->
## Module features, domain aspects, and source architecture

### Feature and domain aspect implementation matrix

| Feature / aspect | Domain model & invariant ownership | Application action, query, persistence & event contract |
| --- | --- | --- |
| **Users and Roles** | Model `users and roles` with explicit value objects, state transitions, and invariant guards inside the domain boundary. | Provide a dedicated application action/query, enforce policy and tenant context, persist inside module-owned tables, and publish post-commit events. |

### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.

### Consuming adapter specifications

- [HTTP API contract](../api/users-roles.md) · [Filament 5](../filament/users-roles.md) · [Livewire 4](../livewire/users-roles.md) · [React + Inertia](../react/users-roles.md) · [Vue + Inertia](../vue/users-roles.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/users-roles.md) · [Next.js](../nextjs/users-roles.md) · [React Native](../react-native/users-roles.md) · [Flutter & Dart](../flutter/users-roles.md)
<!-- core-implementation-plan:end -->
