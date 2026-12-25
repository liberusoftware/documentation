# Liberu Health — Technology Implementation Specifications

## 1. Shared implementation contract
Every host consumes versioned domain/API contracts; resolves authentication, tenant, organisation, site and actor context server-side; enforces authorization on reads, writes, exports, jobs and caches; preserves provenance, versioning, audit, consent and correction semantics; implements loading, empty, validation, denied, conflict, rate-limit, unavailable and retry states; excludes patient data from analytics, telemetry, URLs, crash reports and ordinary logs; supports accessibility, localization, clinical time and portability; and includes contract, authorization, cross-tenant, security, accessibility and recovery tests.

The canonical public API is OpenAPI 3.1 plus FHIR R4 exchange profiles where applicable. Use audience-specific DTOs; never serialize internal ORM models.

## 2. Laravel API + PHP
**Purpose:** Shared HTTP composition root for independently deployed clients.

Use Laravel 13 and the supported PHP baseline from the active Liberu boilerplate; Composer-managed application/packages; Sanctum for first-party sessions/tokens or OAuth2/OIDC for delegated authorization; policies/gates; request validation and explicit DTOs; application services; queued jobs; transactional outbox; OpenAPI 3.1 generation and contract checks.

Route boundaries: /api/v1/healthcare, /clinical, /hospital, /pharmacy, /pharma and /laboratory; /fhir/R4 for exchange. Use RFC 9457 Problem Details, cursor pagination, Idempotency-Key, ETag/If-Match, trace IDs and explicit rate limits. Test routes, policy matrix, tenant isolation, idempotency, concurrency, OpenAPI compatibility, FHIR profiles and queue replay.

Reference: [Laravel API wayfinder](../wayfinders/laravel-api.md), [API architecture](../../architecture/API.md), [backend guide](../../guides/LARAVEL-API-BACKENDS.md).

## 3. Laravel + Filament 5 + Livewire 4
**Purpose:** Initial clinical administration and operations host.

Derive from Liberu Laravel/Filament boilerplate. Filament resources, pages, widgets, relation managers, actions and forms are presentation adapters. Livewire provides server-driven state; actions delegate to application/domain services. Use dedicated panels or explicit panel tenancy for clinical, pharmacy, hospital and governance staff. Apply policies to page access, navigation, actions, bulk actions, exports and relations.

Clinical UX: patient search/match, persistent identity banner, appointment calendar/list, patient summary, encounter workspace, note composition/signature state, observations, diagnoses, allergies, medication reconciliation, orders/results, documents and follow-up. Confirm high-risk actions and make state transitions clear. Test resource and Livewire authorization separately, context switching, hidden-field tampering, exports, accessibility and tenant filters.

Reference: [Filament standard](../../standards/FILAMENT.md), [Livewire standard](../../standards/LIVEWIRE.md), [module architecture](../../architecture/MODULES.md).

## 4. Laravel + Inertia 3 + React 19.2
Laravel owns routes, sessions, CSRF, authorization, validation and writes. Inertia props are explicit allowlisted DTOs. React components use typed props, accessible controls and controlled mutations. Client affordance hiding is not authorization. Use explicit freshness rules and version tokens/conflict recovery. Test page-prop schemas, policies, SSR/hydration privacy, stale writes, accessibility and browser history/context switching.

Reference: [React standard](../../standards/REACT.md), [React/Inertia wayfinder](../wayfinders/laravel-inertia-react.md).

## 5. Laravel + Inertia 3 + Vue 3
Same server authority/security contract as React/Inertia. Use typed Vue SFCs, composables, explicit page props, form helpers and accessible controls. Composables remain presentation-focused; domain validation/authorization stays server-side. Global stores containing patient data require explicit scope, invalidation and logout behavior. Test workflow parity, SSR isolation, conflicts, keyboard/screen-reader and responsive behavior.

Reference: [Vue standard](../../standards/VUE.md), [Vue/Inertia wayfinder](../wayfinders/laravel-inertia-vue.md).

## 6. Next.js + React
Independently deployed React client consuming the approved API. Follow the Liberu Next.js standard. Prefer Server Components for protected reads where suitable; Client Components only for interaction. Route handlers/BFF may adapt APIs but are not a second domain backend. Use OIDC-compatible sessions, secure HTTP-only cookies, CSRF protection, server-side API calls and explicit cache policy. Separate patient/clinician route authorization. Test no shared cache of patient responses, server/client boundaries, API authorization, deep links, CSP, dependencies, accessibility and conflicts.

Reference: [Next.js standard](../../standards/NEXTJS.md), [Next.js plans](../../modules/nextjs/README.md).

## 7. Nuxt 4 + Vue
Independent Vue SSR client and authenticated portals. Use Nuxt SSR for approved pages, typed API composables and server routes only as deliberate BFF. Never share/public-cache authenticated clinical payloads. Keep private runtime config server-only. Validate API data and deep links. Separate public routes from authenticated patient/clinician routes. Test SSR request isolation, hydration privacy, private cache headers, session renewal, secrets and accessibility.

Reference: [Nuxt standard](../../standards/NUXT.md), [Nuxt/Vue wayfinder](../wayfinders/nuxt-vue.md).

## 8. React Native + Expo
Native iOS/Android client. Use Expo-managed or prebuild workflow according to native integrations; typed API client generated from OpenAPI; OIDC authorization-code with PKCE; credentials in Keychain/Keystore-backed secure storage; biometrics as local convenience, not server authorization. Validate universal/app links and notification deep links; push payloads contain no sensitive clinical data. Minimize/encrypt offline data; queue clinical writes only where workflow/conflict policy permits. Test credential revocation, lost device, root/jailbreak risk, notification privacy, links, offline conflicts, accessibility and lifecycle.

Reference: [mobile architecture](../../architecture/MOBILE.md), [React Native modules](../../modules/react-native/README.md).

## 9. Flutter + Dart mobile
Flutter layered presentation/application/data architecture; typed Dart client generated from OpenAPI; OIDC PKCE; secure platform credential storage; platform biometric/notification adapters; account-isolated local state; minimized encrypted offline data; explicit connectivity and synchronization state. Platform channels are behind reviewed interfaces. Test widgets, integration, accessibility, secure storage, revocation, synchronization and conflicts.

Reference: [Flutter mobile wayfinder](../wayfinders/mobile-flutter.md), [mobile architecture](../../architecture/MOBILE.md).

## 10. Dart mobile distribution
Separately versioned Dart/Flutter mobile host when application identity or release boundary requires it. Reuse approved API contracts and shared presentation packages where compatible, while retaining independent app IDs, build/release signing, deep links, notifications, privacy policy and device security review. Do not duplicate clinical domain logic. Test store declarations, iOS/Android release, secure storage, lifecycle, accessibility and API compatibility.

Reference: [Dart mobile wayfinder](../wayfinders/dart-mobile.md).

## 11. Dart desktop
Dedicated desktop distribution for justified clinical administration, pharmacy, laboratory or back-office workflows. Use approved typed APIs and OIDC; store credentials in OS vaults. Support keyboard/focus, resizing, multi-window patient-context isolation, safe printing/export and signed managed updates. Encrypt and scope local caches; workstation network location is not trust. Test Windows/macOS/Linux packaging, signing, update/rollback, window isolation, keyboard/screen-reader, print/export authorization and logout.

Reference: [Dart desktop wayfinder](../wayfinders/dart-desktop.md).

## 12. Full-stack Rust
Alternative full-stack host using stable Rust, Tokio, Axum, SQLx and PostgreSQL; explicit domain/application/infrastructure crates; migrations; structured tracing/OpenTelemetry. Reuse approved React/Vue Inertia 3 frontend packages. Own orchestration, authentication/session/CSRF, teams.id tenancy, migrations, workers and optional /api/v1 parity. Use newtypes for identifiers, validated domain values, explicit errors, parameterized SQL, bounded concurrency and no panics on untrusted input. Match transaction/outbox, audit, provenance and policy behavior across stacks; redact PHI from traces. Verify with rustfmt, Clippy, unit/integration/contract tests, migration/rollback, property/fuzz tests, cross-tenant tests, load/soak tests, SBOM and dependency/license/security scans.

Reference: [Laravel Rust standard](../../standards/LARAVEL-RUST.md), [Rust runbook](../../guides/presentation/LARAVEL-RUST.md), [Rust wayfinder](../wayfinders/laravel-rust.md).

## 13. Full-stack Go
Alternative full-stack host using supported Go, net/http with Chi, pgx/PostgreSQL, explicit domain/application/adapter packages, embedded/versioned SQL migrations, context propagation and OpenTelemetry. Reuse React/Vue Inertia 3 frontend packages. Own routes, sessions/CSRF, teams.id tenancy, domain rules, jobs and optional /api/v1 parity. Use typed identifiers, meaningful interfaces, explicit errors and context deadlines. Enforce tenant scope for all queries/jobs, parameterized SQL, bounded bodies/concurrency, secure cookies/CSRF, idempotency and transactional outbox. Verify gofmt, go vet, static analysis, unit/integration/contract tests, race detector, migration/rollback, fuzzing, cross-tenant, load/soak, SBOM and dependency/license/security scans.

Reference: [Laravel Go standard](../../standards/LARAVEL-GO.md), [Go runbook](../../guides/presentation/LARAVEL-GO.md), [Go wayfinder](../wayfinders/laravel-go.md).

## 14. Cross-stack parity and version policy
All hosts implement the same named workflows and observable contract. Shared conformance covers identity resolution, tenant isolation, consent, record versioning, medication lifecycle, appointment lifecycle, order/result lifecycle, idempotency, error semantics, audit and FHIR mappings. Compilation or generated skeletons alone are not completion. Pin versions in lockfiles/CI; verify upstream support before provisioning; patch promptly; major upgrades require ADR, migration plan, dependency audit and regression/conformance run.
