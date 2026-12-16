# Wayfinder technical specification: Laravel API Backend

This is the technology-specific implementation specification for `laravel-api` project hosts. Product wayfinder issues embed the method and a condensed form of this specification, and link here for the durable reference.

- Boilerplate template: https://github.com/liberusoftware/project-boilerplate-laravel-api
- Reusable module foundation: https://github.com/liberusoftware/module-boilerplate-filament
- Capability skeleton catalog: [`modules/api/README.md`](../../modules/api/README.md)
- Specification layer directories in product docs: `api/`
- Adapter identity pattern: `module-{capability}-api`
- Consumes product `-laravel-api`: is the product `-laravel-api` host itself

## Delivery boundary

Dedicated Laravel 13 / PHP 8.5 HTTP API composition root serving Next.js, Nuxt, React Native, Flutter, and Dart clients over versioned `/api/v1` OpenAPI 3.1 contracts with RFC 9457 Problem Details, Sanctum/OAuth 2 PKCE, `X-Team-ID` tenancy, `Idempotency-Key`, and `If-Match` concurrency.

## Authoritative documentation

- [API architecture](../../architecture/API.md)
- [API implementation standard](../../standards/API.md)
- [Laravel standard](../../standards/LARAVEL.md)
- [Modules architecture](../../architecture/MODULES.md)
- [Tenancy specification](../../architecture/TENANCY.md)
- [Policies and permissions](../../architecture/POLICY.md)
- [Laravel API backends guide](../../guides/LARAVEL-API-BACKENDS.md)
- [Composer lifecycle guide](../../guides/COMPOSER.md)
- [Module index](../../modules/api/README.md)
- [Implementation evidence](../../standards/IMPLEMENTATION-EVIDENCE.md)
- [Testing / coverage policy](../../standards/TESTING.md)

## Robust implementation method

1. Start from `project-boilerplate-laravel-api`; install from `composer.lock`; configure `.env`; run `php artisan migrate` and `php artisan test`.
2. Configure the canonical `/api/v1` middleware pipeline in strict order per `standards/API.md` §3: RequestID/CorrelationID, content negotiation, CORS, Sanctum/OAuth 2 auth, token abilities, `ResolveApiTeamContext` (`X-Team-ID`), rate limiting, and `EnforceIdempotencyKey`.
3. Register the global RFC 9457 `application/problem+json` exception renderer in `bootstrap/app.php` so every `4xx`/`5xx` returns canonical Liberu Problem Details with `request_id` and zero stack-trace leakage.
4. Install each required core domain package and its one-to-one API adapter (`module-{capability}-api` repo / `liberusoftware/{capability}-api` Composer package) via Composer, keeping `/modules` committed alongside `composer.lock`.
5. Author and validate `openapi/v1/{capability}.yaml` (OpenAPI 3.1.0, `x-liberu-*` metadata, `additionalProperties: false` on request bodies, explicit error/pagination/operation schemas) before implementing controllers.
6. Implement thin single-action controllers, FormRequests, Policy checks, and explicit DTO `JsonResource` classes—never serialize raw Eloquent models.
7. Enforce `Idempotency-Key` (SHA-256 fingerprint, 24h retention, `Idempotency-Replayed: true`, `409`/`428`), strong `ETag`/`If-Match` (`412`/`428`), cursor pagination (`page[size]`/`page[after]`), and `202 Accepted` async `Operation` resources.
8. Bundle enabled module fragments into `openapi/v1/bundled.yaml` in CI; fail on collisions, Spectral lint errors, or unintended breaking changes (`oasdiff`).
9. Prove evidence: Pest 5 contract, auth, two-team `404` concealment, idempotency, concurrency, rate-limit, webhook signing, and coverage-gate suites pass on a clean locked install.

## Technical specification

### Host ownership
- This repository is the product's dedicated Laravel 13 / PHP 8.5 HTTP API composition root serving independent Next.js, Nuxt, React Native, Flutter, and Dart clients.
- Domain modules own business rules, policies, persistence, and events; one-to-one API adapters (`module-{capability}-api` / `liberusoftware/{capability}-api`) own FormRequests, Controllers, DTO Resources, and OpenAPI 3.1 fragments.
- Keep installed `/modules` committed alongside `composer.lock`; never collapse multiple independent domain modules into a monolithic controller layer.

### Transport and session
- Expose versioned `/api/v1/{module}/{resources}` REST endpoints plus `GET /api/v1/health` and `GET /api/v1/meta`.
- Support Sanctum stateful SPA/BFF, revocable Sanctum tokens, OAuth 2.0 Authorization Code + PKCE (`S256` only), and service credentials per `architecture/API.md` §13.
- Use flat `data`/`links`/`meta` JSON envelopes, `application/merge-patch+json` for `PATCH`, RFC 9457 `application/problem+json` errors, IETF `RateLimit`/`Retry-After` headers, and Standard Webhooks signing.

### Package and directory contracts
- GitHub repositories use `module-{capability}-api`; new Composer packages omit `module-` (`liberusoftware/{capability}-api`) while existing published manifests remain authoritative (`MODULES.md` §9).
- Every API adapter ships `openapi/v1/{capability}.yaml` and passes one-to-one boundary + zero-`App\` architecture tests.

### Security and tenancy
- Resolve workspace context from token claims or `X-Team-ID` validated against active `team_user` membership; reject unknown query parameters with `422` and conceal cross-tenant lookups with `404`.
- Enforce both token scopes (`abilities:`/`ability:`) and domain policies; never expose unallowlisted model attributes or secrets.

### Verification and release
- Enforce OpenAPI 3.1 bundling, linting, breaking-change detection, full HTTP status/error contract tests, and the `standards/TESTING.md` coverage gate before tagging bare SemVer releases.

## Related

- [Implementation wayfinders guide](../IMPLEMENTATION-WAYFINDERS.md)
- [Issue matrix](../IMPLEMENTATION-ISSUES.md)
- [Repository map](../REPOSITORIES.md)
