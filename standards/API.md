# Liberu API Implementation Standard

**Status:** Source of truth<br>
**Applies to:** `module-{capability}-api` packages, `project-{product}-laravel-api` backend hosts, and `/api/v1` endpoints exposed by Laravel PHP, Laravel Rust, and Laravel Go hosts<br>
**Related specifications:** [architecture/API.md](../architecture/API.md) · [architecture/MODULES.md](../architecture/MODULES.md) · [architecture/TENANCY.md](../architecture/TENANCY.md) · [guides/LARAVEL-API-BACKENDS.md](../guides/LARAVEL-API-BACKENDS.md) · [projects/wayfinders/laravel-api.md](../projects/wayfinders/laravel-api.md) · [standards/TESTING.md](TESTING.md)

## 1. Purpose

The API layer is a thin, contract-first HTTP adapter over authoritative domain capabilities. It validates transport structure, resolves trusted actor and team context, enforces scopes and domain policies, delegates to domain actions and queries, and serializes allowlisted DTO responses. It never becomes a second domain model or writes directly to another module's tables.

All wire-level rules—URL grammar, OpenAPI 3.1 extensions, RFC 9457 Problem Details, cursor pagination, filter/sort/include allowlists, Sanctum/OAuth 2 PKCE authentication, `Idempotency-Key`, `If-Match` ETags, asynchronous `Operation` resources, IETF `RateLimit` headers, and Standard Webhooks signing—are defined normatively in [architecture/API.md](../architecture/API.md). This standard defines how engineers implement and verify them consistently.

## 2. Package layout and one-to-one ownership

Each independent domain module requiring HTTP exposure has one matching API adapter repository (`module-{capability}-api`; new Composer package `liberusoftware/{capability}-api` per [MODULES.md §9](../architecture/MODULES.md#9-naming-conventions)):

```text
module-{capability}-api/
├── composer.json               # type: "liberu-module", depends on matching core module only
├── module.json
├── openapi/
│   └── v1/
│       └── {capability}.yaml   # Validated OpenAPI 3.1.0 fragment + schemas
├── routes/
│   └── api.php                 # Versioned /api/v1/{module}/... routes
├── src/
│   ├── Http/
│   │   ├── Controllers/        # Single-action or thin REST controllers
│   │   ├── Requests/           # FormRequest transport validators
│   │   └── Resources/          # Explicit DTO -> JSON Resources (never Model::toArray())
│   └── {Capability}ApiServiceProvider.php
└── tests/
    ├── Architecture/           # One-to-one boundary + zero App\ coupling checks
    ├── Contract/               # OpenAPI 3.1 parity & Problem Details assertions
    └── Feature/                # Auth, tenant isolation, idempotency, concurrency, errors
```

## 3. Host middleware pipeline order (`project-{product}-laravel-api`)

Every `/api/v1` route group must execute middleware in a deterministic order so correlation, rate limits, authentication, tenant resolution, idempotency, and error formatting work consistently:

1. **Request / Correlation ID (`AttachRequestContext`):** Validate or generate `X-Correlation-ID` and `X-Request-ID`; attach them to structured logs and every response/error.
2. **Content negotiation & size bounds:** Enforce `Accept: application/json`, valid `Content-Type` (`application/json` or `application/merge-patch+json` on `PATCH`), and payload byte limits (`413` / `415` / `406`).
3. **CORS & Trusted Proxies:** Apply explicit origin allowlist (`Access-Control-Allow-Credentials` only for verified first-party SPA origins; never `*` with credentials).
4. **Authentication (`auth:sanctum` / OAuth 2):** Authenticate actor or service identity; fail with `401` + `WWW-Authenticate: Bearer` when missing/invalid.
5. **Scope / Ability check (`abilities:` / `ability:`):** Verify token scopes satisfy the endpoint's declared scope requirement; fail with `403` Problem Details otherwise.
6. **Tenant / Team context (`ResolveApiTeamContext`):** Resolve `teams.id` from token claim or validated `X-Team-ID` header against active `team_user` membership; set Spatie team context and fail closed (`403`/`404`) when invalid.
7. **Rate limiting (`throttle:{class}`):** Enforce credential/team/cost-class rate limits and emit `RateLimit-Policy`, `RateLimit`, and `Retry-After` on `429`.
8. **Idempotency (`EnforceIdempotencyKey`):** On required `POST` commands, validate `Idempotency-Key` (`428` if missing), fingerprint the request, replay completed responses with `Idempotency-Replayed: true`, and reject payload mismatches or in-flight collisions with `409`.
9. **Controller → FormRequest → Domain Policy → Domain Action/Query → API Resource:** Validate input shape, enforce domain policy, check `If-Match` ETag preconditions (`428`/`412`), execute the domain use case, and serialize an explicit DTO resource.

## 4. Reference Laravel 13 controller, request, and resource pattern

Controllers remain thin, typed, and single-responsibility:

```php
<?php

declare(strict_types=1);

namespace Liberu\Billing\Invoices\Api\Http\Controllers;

use Illuminate\Http\JsonResponse;
use Illuminate\Support\Facades\Gate;
use Liberu\Billing\Invoices\Actions\FinalizeInvoiceAction;
use Liberu\Billing\Invoices\Api\Http\Requests\FinalizeInvoiceRequest;
use Liberu\Billing\Invoices\Api\Http\Resources\InvoiceResource;
use Liberu\Billing\Invoices\Contracts\FindInvoiceQuery;
use Liberu\OrganizationsTeams\Contracts\TeamContext;

final class FinalizeInvoiceController
{
    public function __invoke(
        string $invoiceId,
        FinalizeInvoiceRequest $request,
        TeamContext $teamContext,
        FindInvoiceQuery $findInvoice,
        FinalizeInvoiceAction $finalizeInvoice,
    ): JsonResponse {
        $invoice = $findInvoice->forTeamOrFail($teamContext->teamId(), $invoiceId);

        Gate::authorize('finalize', $invoice);

        $result = $finalizeInvoice->execute(
            invoiceId: $invoice->id,
            teamId: $teamContext->teamId(),
            actorId: $request->user()->getAuthIdentifier(),
            expectedEtag: $request->requiredIfMatch(),
            reason: $request->validated('reason'),
        );

        return InvoiceResource::make($result->invoice)
            ->response()
            ->setStatusCode(200)
            ->header('ETag', $result->etag);
    }
}
```

Key implementation rules:
- **Never serialize Eloquent models directly:** `InvoiceResource::toArray()` maps explicit, audience-allowlisted DTO properties (`snake_case`) and never leaks private columns, secrets, or hidden relationships.
- **Global RFC 9457 exception renderer:** Register a single host exception renderer in `bootstrap/app.php` that maps `AuthenticationException` (`401`), `AuthorizationException` (`403`), `ModelNotFoundException` (`404`), `ValidationException` (`422` with RFC 6901 JSON Pointers), `ThrottleRequestsException` (`429`), domain conflict/precondition exceptions (`409`/`412`/`428`), and unexpected `Throwable` (`500`) to `application/problem+json` with `request_id` and zero stack-trace leakage.
- **Explicit query allowlists:** Reject unknown `filter[...]`, `sort`, `fields[...]`, or `include` parameters with `422` (`unsupported_query_parameter`). Enforce cursor pagination defaults (`page[size]=25`, max `100`) and max `include` depth `2`.

## 5. Cross-runtime parity (Laravel Rust and Laravel Go)

When a full-stack [Laravel Rust](LARAVEL-RUST.md) (`project-{product}-laravel-rust`) or [Laravel Go](LARAVEL-GO.md) (`project-{product}-laravel-go`) host exposes `/api/v1` endpoints, it must satisfy the **exact same wire specification** as `project-{product}-laravel-api`:

- Identical OpenAPI 3.1.0 fragments, `operationId`s, `snake_case` JSON payloads, and flat `data`/`links`/`meta` envelopes.
- Identical `application/problem+json` RFC 9457 error shapes and canonical `type` URIs.
- Identical `X-Team-ID` membership validation, `Idempotency-Key` SHA-256 fingerprinting, strong `ETag` / `If-Match` concurrency checks, `RateLimit` headers, and Standard Webhooks `HMAC-SHA256` verification.
- Independent web, mobile, and desktop clients must be able to target any compliant backend implementation without wire-format branching.

## 6. OpenAPI 3.1 contract validation and CI gates

Every API module and `-laravel-api` host runs these automated checks in CI:

1. **Fragment lint:** Validate `openapi/v1/{module}.yaml` against OpenAPI 3.1.0 and Liberu Spectral/Redocly rules (requiring `operationId`, `x-liberu-*` metadata, `additionalProperties: false` on request schemas, and Problem Details error responses).
2. **Host bundling & collision detection:** Bundle all enabled module fragments into `openapi/v1/bundled.yaml` and fail on duplicate paths, `operationId`s, schema names, or scope declarations.
3. **Breaking-change detection:** Diff the bundled specification against the previous released tag (e.g., `oasdiff breaking`) and block unintentional breaking changes within `/api/v1`.
4. **Runtime contract parity tests:** Execute Pest 5 (or Rust/Go contract tests) validating live JSON responses and Problem Details payloads against the OpenAPI 3.1 schemas.

## 7. Delivery and verification checklist

Before release, every API module and host must verify:

- [ ] One-to-one ownership: adapter presents exactly one independent domain module and has zero `App\` coupling or cross-module table access.
- [ ] Complete audience-to-operation matrix (`public`, `customer`, `partner`, `staff`, `management`, `service`) enforced by tests.
- [ ] Positive and negative tests for `200`/`201`/`202`/`204`, `400`, `401`, `403`, concealment-safe `404` across two teams, `409` (state & idempotency mismatch/in-flight), `412` (stale ETag), `422` (field & invalid query params), `428` (missing `If-Match`/`Idempotency-Key`), and `429` (`Retry-After` + `RateLimit`).
- [ ] Idempotency replay (`Idempotency-Replayed: true`), optimistic concurrency recovery, and asynchronous `Operation` polling/cancellation tested.
- [ ] Webhook signature verification, ±300s replay rejection, secret rotation overlap, SSRF egress blocking, and deduplication tested where applicable.
- [ ] Coverage policy satisfied ([TESTING.md §13](TESTING.md#13-coverage-policy): 100% greenfield or approved upward-ratcheting extraction floor).
- [ ] OpenAPI 3.1 fragment validated, bundled without collisions, and free of unapproved breaking changes.
