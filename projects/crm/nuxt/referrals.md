# CRM: Referrals Nuxt

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#referrals). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

## Canonical one-to-one Nuxt 4 implementation

**Nuxt package:** `module-crm-referrals-nuxt`
**Matching domain module:** `crm-referrals`
**Application:** CRM
**Source feature:** [Referrals](../features/referrals.md)
**Architecture:** [NUXT.md](../../../standards/NUXT.md) · [API.md](../../../architecture/API.md) · [Matching API module](../api/referrals.md) · [MODULES.md](../../../architecture/MODULES.md) · [TESTING.md](../../../standards/TESTING.md)

## 1. Purpose and ownership

This optional Nuxt 4 presentation package presents exactly one matching API module. It contributes reusable pages, layouts, components, composables, typed API clients, and actions to application-owned Nuxt applications while delegating authorization, validation, team context, persistence, and business rules to the `crm-referrals` public API boundary. It must not contain another module's UI or depend on application `App\` classes.

## 2. Module-specific surfaces

- **Referral programs extending AffiliateProgramContract:** page/component/composable/API-action behavior for this module's authorized workflow.
- **Links/codes via ReferralAttributionContract:** page/component/composable/API-action behavior for this module's authorized workflow.
- **Advocates and referred prospects:** page/component/composable/API-action behavior for this module's authorized workflow.
- **Qualification via ConversionRecorderContract:** page/component/composable/API-action behavior for this module's authorized workflow.
- **Rewards via RewardFulfillmentContract:** page/component/composable/API-action behavior for this module's authorized workflow.
- **Fraud/duplicate controls via FraudAndSelfReferralPolicyContract:** page/component/composable/API-action behavior for this module's authorized workflow.
- **Status and multi-touch attribution:** page/component/composable/API-action behavior for this module's authorized workflow.

## 3. Nuxt 4 implementation

- Register a stable `module-crm-referrals-nuxt` Nuxt module or layer and expose only prefixed exports from this package; applications compose it explicitly.
- Keep pages under `app/pages`, shared UI under `app/components`, data access under `app/composables`, and typed contracts under `shared/`.
- Use typed API clients, `useFetch`/`useAsyncData`, composables, route metadata, loading/error states, and accessible components over the matching API contract; never duplicate server-side invariants in client validation.
- Resolve actor, team, locale, and sensitive-field visibility through trusted API context and fail closed when required context is missing.

### Capability mapping

- `referral-programs-extending-affiliateprogramcontract`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.
- `links-codes-via-referralattributioncontract`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.
- `advocates-and-referred-prospects`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.
- `qualification-via-conversionrecordercontract`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.
- `rewards-via-rewardfulfillmentcontract`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.
- `fraud-duplicate-controls-via-fraudandselfreferralpolicycontract`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.
- `status-and-multi-touch-attribution`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.

## 4. API contract and Nuxt consumption

- Consume only the matching API module linked above; use its documented OpenAPI schemas, routes, authentication, permissions, team context, pagination, errors, and operation semantics.
- Keep a typed API client and module-local composables under the package boundary; use `useFetch` or `useAsyncData` for SSR-safe reads and `$fetch` for event-driven mutations.
- Forward Sanctum cookies or approved authorization headers through a controlled client boundary; never persist long-lived tokens in browser storage or expose secrets in SSR payloads.
- Validate client input for user experience, but rely on the API for authoritative authorization, validation, concurrency, idempotency, and business invariants.
- Map loading, empty, stale, unauthorized, forbidden, validation, rate-limit, and server-error responses to accessible UI states.

## 5. Security and verification

- Prove allowed, denied, wrong-team, invalid, stale/concurrent, duplicate, partial-failure, and recovery paths for every exposed surface.
- Add package discovery/collision, architecture-boundary, authorization, team-context, accessibility, localization, and minimal-host installation tests.
- Test observable browser and SSR behavior with Vitest, Vue Test Utils, Playwright, TypeScript, and the supported Nuxt 4/Vue 3 stack; domain behavior remains covered by the owning module.

## 6. Definition of done

- Package identity, public exports, API dependency, and module dependency match `crm-referrals` one-to-one.
- Every required route or application surface has an explicit page/component/composable/API-action mapping and no undeclared surface is discovered.
- Production build, route generation, API contract compatibility, authorization, team isolation, accessibility, compatibility, and meaningful TypeScript coverage gates pass.

<!-- layer-implementation-plan:start -->
## Structured feature plan, skeleton repository, and source evidence

| Delivery boundary | Repository / specification | Role in implementation |
| --- | --- | --- |
| Product Nuxt 4 host skeleton | [`project-crm-nuxt-vue`](https://github.com/liberusoftware/project-crm-nuxt-vue) | Standalone Nuxt 4 + Vue 3 application shell, Nitro server handlers, and SSR runtime config ([template](https://github.com/liberusoftware/project-boilerplate-nuxt-vue) · [wayfinder](../../wayfinders/nuxt-vue.md) · [runbook](../../../guides/presentation/NUXT.md)) |
| Shared product API backend | [`project-crm-laravel-api`](https://github.com/liberusoftware/project-crm-laravel-api) (or `/api/v1` parity on `project-crm-laravel-go` / `project-crm-laravel-rust`) | Authoritative HTTP composition root (Laravel PHP, Go, or Rust) publishing versioned `/api/v1` endpoints ([backend guide](../../../guides/LARAVEL-API-BACKENDS.md) · [API plan](../api/referrals.md)) |
| Capability Nuxt module skeleton | [`module-crm-referrals-nuxt`](https://github.com/liberusoftware/module-crm-referrals-nuxt) (`@liberusoftware/module-crm-referrals-nuxt`) | Reusable Nuxt 4 components, composables, and typed DTO parsers ([foundation](https://github.com/liberusoftware/module-boilerplate-nuxt) · [catalog](../../../modules/skeletons/nuxt-vue.md)) |

### Nuxt 4 feature, SSR, and API integration matrix

| Feature / aspect | Nuxt 4 page, Vue component & composable contract | SSR cache isolation, `$fetch` command & recovery contract |
| --- | --- | --- |
| **Referral programs extending AffiliateProgramContract** | Expose composable and Vue 3 component for `referral programs extending affiliateprogramcontract` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/referrals.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-crm-laravel-api`. |
| **Links/codes via ReferralAttributionContract** | Expose composable and Vue 3 component for `links/codes via referralattributioncontract` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/referrals.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-crm-laravel-api`. |
| **Advocates and referred prospects** | Expose composable and Vue 3 component for `advocates and referred prospects` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/referrals.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-crm-laravel-api`. |
| **Qualification via ConversionRecorderContract** | Expose composable and Vue 3 component for `qualification via conversionrecordercontract` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/referrals.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-crm-laravel-api`. |
| **Rewards via RewardFulfillmentContract** | Expose composable and Vue 3 component for `rewards via rewardfulfillmentcontract` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/referrals.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-crm-laravel-api`. |
| **Fraud/duplicate controls via FraudAndSelfReferralPolicyContract** | Expose composable and Vue 3 component for `fraud/duplicate controls via fraudandselfreferralpolicycontract` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/referrals.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-crm-laravel-api`. |
| **Status and multi-touch attribution** | Expose composable and Vue 3 component for `status and multi-touch attribution` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/referrals.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-crm-laravel-api`. |

### Observed domain and transport source evidence

| Observed core query | Public method signatures |
| --- | --- |
| [ReferralQuery.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-referrals/src/Queries/ReferralQuery.php) | `public function programs(int $teamId)`<br>`public function referrals(int $teamId)`<br>`public function rewards(int $teamId)` |

| Observed core action / service / policy | Public method signatures |
| --- | --- |
| [CreateProgram.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-referrals/src/Actions/CreateProgram.php) | `public function __construct(private readonly ReferralPolicy $policy)`<br>`public function execute(int $teamId, int $userId, array $input): ReferralProgram` |
| [CreateReferral.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-referrals/src/Actions/CreateReferral.php) | `public function __construct(private readonly ReferralPolicy $policy)`<br>`public function execute(int $teamId, int $userId, array $input): Referral` |
| [IssueReward.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-referrals/src/Actions/IssueReward.php) | `public function __construct(private readonly ReferralPolicy $policy)`<br>`public function execute(int $teamId, int $userId, array $input): ReferralReward` |
| [QualifyReferral.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-referrals/src/Actions/QualifyReferral.php) | `public function __construct(private readonly ReferralPolicy $policy)`<br>`public function execute(int $teamId, int $userId, int $referralId, string $status): Referral` |
| [UpdateReferral.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-referrals/src/Actions/UpdateReferral.php) | `public function __construct(private readonly ReferralPolicy $policy)`<br>`public function execute(int $teamId, int $userId, int $referralId, array $input): Referral` |
| [ReferralPolicy.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-referrals/src/Services/ReferralPolicy.php) | `public function canManage(int $teamId, int $userId): bool` |

| Observed storage model | Fillable attributes (review sensitivity for DTO projection) |
| --- | --- |
| [Referral.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-referrals/src/Models/Referral.php) | No literal fillable array detected; inspect the model and API schema. |
| [ReferralProgram.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-referrals/src/Models/ReferralProgram.php) | No literal fillable array detected; inspect the model and API schema. |
| [ReferralReward.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-referrals/src/Models/ReferralReward.php) | No literal fillable array detected; inspect the model and API schema. |

| Observed API controller | Handler signatures |
| --- | --- |
| [ReferralsController.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-referrals-api/src/Http/Controllers/ReferralsController.php) | `public function programs(Request $r, ReferralQuery $q)`<br>`public function program(Request $r, CreateProgram $a)`<br>`public function referrals(Request $r, ReferralQuery $q)`<br>`public function referral(Request $r, CreateReferral $a)`<br>`public function qualify(Request $r, int $referral, string $status, QualifyReferral $a)`<br>`public function reward(Request $r, IssueReward $a)`<br>`public function rewards(Request $r, ReferralQuery $q)` |

**Observed route declarations:**

[modules/crm-referrals-api/routes/api.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-referrals-api/routes/api.php)

```php
Route::middleware('auth:sanctum')->prefix('api/v1/crm/referrals')->group(function (): void {
Route::get('/programs', [ReferralsController::class, 'programs']);
Route::post('/programs', [ReferralsController::class, 'program']);
Route::get('/referrals', [ReferralsController::class, 'referrals']);
Route::post('/referrals', [ReferralsController::class, 'referral']);
Route::post('/referrals/{referral}/{status}', [ReferralsController::class, 'qualify'])->whereIn('status', ['qualified', 'rejected', 'converted']);
Route::get('/rewards', [ReferralsController::class, 'rewards']);
Route::post('/rewards', [ReferralsController::class, 'reward']);
```
<!-- layer-implementation-plan:end -->
