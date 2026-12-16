# Liberu API Architecture

## Canonical Design and Implementation Specification

**Applies to:** Module APIs, project/application APIs, marketplace apps, provider connectors, webhooks, generated SDKs, and internal service integrations
**Related standards:** [MODULES.md](MODULES.md) · [projects/boilerplate/BOILERPLATE.md](../projects/boilerplate/BOILERPLATE.md) · [THEMES.md](../standards/THEMES.md) · [REPOSITORIES.md](REPOSITORIES.md) · [DOCUMENTATION.md](../standards/DOCUMENTATION.md) · [TESTING.md](../standards/TESTING.md)

## 1. Purpose

Liberu APIs expose module capabilities without exposing private implementation. They must remain consistent across independently deployable repositories, safe for tenant and financial data, usable by first-party interfaces and third parties, and evolvable without forcing coordinated upgrades of every product.

This document defines the shared API contract. Product scopes define which resources and actions exist. `MODULES.md` defines package ownership and dependency direction. `projects/boilerplate/BOILERPLATE.md` owns identity, tokens, service identities, scopes, rate-limit infrastructure, webhooks, audit, and integrations.

## 2. API principles

1. **Owner-defined:** only the module owning a record defines its authoritative write API.
2. **Explicit exposure:** installing a module does not automatically publish every model or action.
3. **Contract-first:** public behavior is described and reviewed before implementation.
4. **Consistent:** naming, errors, pagination, authentication, idempotency, and observability follow this specification.
5. **Least privilege:** credentials and scopes grant only required operations and tenant context.
6. **Provider-neutral:** product APIs never expose vendor SDK types or provider payloads as domain contracts.
7. **Asynchronous where needed:** slow, external, bulk, and failure-prone work returns an operation and runs through queues.
8. **Retry-safe:** retried writes, webhooks, imports, payments, and provisioning use idempotency and deduplication.
9. **Traceable:** requests, state changes, events, provider calls, and failures share correlation and audit context.
10. **Backward compatible:** released contracts are versioned, tested, documented, and deprecated before removal.
11. **Privacy-aware:** APIs minimize, classify, authorize, retain, and redact data by purpose.
12. **Accessible documentation:** every public API provides useful examples, schemas, errors, and a tested quick start.
13. **One module, one API adapter:** every independent domain module requiring HTTP API access has its own matching API presentation module; product-wide API packages do not absorb several independent module APIs.

## 3. API categories

| Category                | Purpose                                                                                 | Ownership                                                  |
| ----------------------- | --------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| Module API              | Exposes exactly one independent module's supported resources, queries, and actions      | That module's matching optional API presentation package   |
| Application API         | Curates module APIs into a coherent product/project surface                             | Host application's composition layer                       |
| Internal contract API   | Synchronous PHP contract or private service endpoint used between required capabilities | Owning contract/core package                               |
| Connector API           | Connects a Liberu contract to an external provider                                      | Independent provider-adapter module                        |
| Marketplace API         | Installs, authorizes, configures, meters, and monitors third-party apps                 | Boilerplate marketplace/integration capabilities           |
| Webhook API             | Receives external facts or delivers Liberu domain events                                | Owning connector/module plus shared webhook infrastructure |
| Management API          | Operates modules, jobs, integrations, health, and deployment-safe lifecycle             | Boilerplate/authorized operations packages                 |
| Headless/Storefront API | Delivers purpose-specific public/customer content and commerce experiences              | CMS/Ecommerce presentation packages                        |

An application may expose a smaller curated surface than the sum of installed module APIs. Private/internal endpoints must not become publicly reachable through routing accidents.

## 4. Package and repository design

Domain packages do not depend on HTTP controllers, OpenAPI tools, or a specific transport. Every independent domain module requiring an HTTP API has one matching API presentation package.

In accordance with [MODULES.md §9](MODULES.md#9-naming-conventions), **GitHub repository slugs** use the `module-` prefix (`module-{independent-module-name}-api`), while **new Composer/Packagist package names omit `module-`** (`liberusoftware/{independent-module-name}-api`). Existing published manifests that already declare `liberusoftware/module-*-api` remain authoritative for backwards compatibility.

| Domain module | GitHub repository (`liberusoftware/*`) | New Composer / Packagist name | Installed directory |
| --- | --- | --- | --- |
| `cms-content` | `module-cms-content-api` | `liberusoftware/cms-content-api` | `/modules/cms-content-api` |
| `cms-pages` | `module-cms-pages-api` | `liberusoftware/cms-pages-api` | `/modules/cms-pages-api` |
| `billing-invoices` | `module-billing-invoices-api` | `liberusoftware/billing-invoices-api` | `/modules/billing-invoices-api` |
| `payment-core` | `module-payment-core-api` | `liberusoftware/payment-core-api` | `/modules/payment-core-api` |

```text
liberusoftware/payment-contracts
        ^
liberusoftware/payment-core
        ^
liberusoftware/payment-core-api   # repo: module-payment-core-api (requests, resources, routes, OpenAPI fragment)
```

For full-stack [Laravel Rust](../standards/LARAVEL-RUST.md) and [Laravel Go](../standards/LARAVEL-GO.md) hosts that expose `/api/v1` endpoints, the same wire contract, OpenAPI 3.1 schemas, Problem Details, and status codes apply natively within `module-{capability}-laravel-rust` and `module-{capability}-laravel-go`.

API packages are Composer modules installed under `/modules` according to `MODULES.md`. Each API module declares its one matching domain module as a required dependency, invokes only that module's public domain actions/queries and policies, and owns only that module's HTTP contract. It never reimplements business rules, queries another module's private tables, or exposes another independent module's resources for convenience.

An umbrella API package such as `module-cms-api` must not own endpoints for content, pages, media, navigation, publishing, and workflows when those are independent domain modules. The application composes the matching API modules and may publish a unified external specification or façade without changing their ownership.

One matching API module covers all required audiences and route groups for its domain module—public, customer, partner, staff, management, internal service, or other HTTP surfaces. It documents an audience-to-operation matrix and applies distinct authentication, scopes, policies, rate limits, and exposure rules as required.

Each independent API or connector repository includes:

- `composer.json` and `module.json` with capabilities and compatibility;
- routes, controllers/handlers, requests, resources, policies, and API tests;
- an OpenAPI fragment and examples;
- scope and permission declarations;
- changelog, migration/deprecation notes, README, generated test coverage, and operational runbook.

CI fails when an API module does not match exactly one independent domain module, declares operations owned by another module, or omits a declared audience/operation mapping. Cross-module endpoints belong to the host application's composition layer and delegate to each owning module rather than moving ownership into either API package.

## 5. Protocols and formats

### 5.1 REST default

JSON over HTTPS REST is the default public interface. Use standard HTTP semantics, status codes, conditional requests, caching, and content negotiation. State-changing operations never use `GET`.

### 5.2 GraphQL

GraphQL is optional for read-heavy, multi-resource client experiences where it materially reduces round trips. It must use the same actions, queries, policies, tenant context, rate/cost controls, and audit rules as REST.

- Use persisted/allowlisted queries for public production clients where feasible.
- Enforce query depth, complexity, pagination, field authorization, and timeouts.
- Avoid exposing Eloquent models or auto-generated mutations directly.
- Version through schema evolution and deprecation; breaking removals follow the API lifecycle.

GraphQL does not replace webhooks, domain events, bulk operations, or provider connectors.

### 5.3 Webhooks and events

Webhooks deliver facts asynchronously across trust boundaries. Internal domain events use the event/outbox rules in `MODULES.md`. A webhook payload is a stable external contract and must not be a raw internal event serialization.

### 5.4 Files and streams

Large uploads/downloads use shared Files and Media contracts, temporary signed URLs, multipart/resumable transfer where required, size/type/hash validation, malware scanning, and authorization at issuance and use. Do not place large binary data in JSON or webhook bodies.

## 6. URL and naming conventions

Public REST APIs use:

```text
https://{host}/api/v1/{module}/{resources}
```

Examples:

```text
GET  /api/v1/crm/contacts
GET  /api/v1/crm/contacts/{contact_id}
POST /api/v1/billing/subscriptions
POST /api/v1/accounting/invoices/{invoice_id}/finalize
GET  /api/v1/operations/{operation_id}
```

Rules:

- Use lowercase kebab-case URL segments and plural resource nouns.
- Use opaque stable ULID strings for Liberu resource identifiers.
- Do not expose database sequence assumptions or provider identifiers as primary IDs.
- Standard CRUD uses collection/resource routes; domain behavior uses an explicit action subresource such as `/finalize`, `/approve`, or `/cancel`.
- Avoid RPC-like generic routes such as `/execute`, `/process`, or `/update-status`.
- Nested routes express true ownership and remain shallow; filter relationships instead of creating deeply nested URLs.
- Application APIs may offer stable unprefixed product resources when the application owns the public contract and collision policy. Module ownership remains documented in OpenAPI metadata.

JSON property names use `snake_case`. Public names remain stable after release.

### 6.1 Operation ID grammar

Every OpenAPI operation declares a globally unique, dot-separated `operationId` using lowercase segments:

```text
{module}.{resource}.{action}
```

Examples: `crm.contacts.list`, `crm.contacts.show`, `crm.contacts.create`, `billing.invoices.finalize`, `enterprise.finance.post`, `operations.show`, `operations.cancel`. Standard CRUD action verbs are `list`, `show`, `create`, `update`, `delete`; domain commands use explicit imperative verbs (`finalize`, `approve`, `capture`, `refund`, `cancel`, `rotate`).

## 7. API versioning and lifecycle

The major version appears in the path (`/api/v1`). Minor compatible additions do not change the path. Every API host exposes unauthenticated liveness (`GET /api/v1/health`) and safe contract metadata (`GET /api/v1/meta`, returning supported major versions and OpenAPI spec version without internal stack/secret disclosure).

### Compatible changes

- Add optional response fields, endpoints, event types, enum descriptions, or optional request properties.
- Add pagination/filter capabilities without changing existing results unexpectedly.
- Relax a validation rule only when security and domain invariants remain intact.

Clients must ignore unknown response properties. Servers must not silently reinterpret an existing property.

### Breaking changes

- Remove or rename endpoints, fields, scopes, event types, or enum values.
- Change property type, meaning, required status, default, authorization, or ordering contract.
- Change money, timezone, pagination, identifier, or error semantics.

Breaking changes require a new major API version or an approved migration strategy. Support overlapping major versions for a documented window (minimum 6 months for external/mobile/desktop binary clients unless an emergency security fix shortens it).

### Deprecation and Sunset headers

Deprecated endpoints and versions must emit standard HTTP lifecycle headers on responses:

```http
Deprecation: @1782864000
Sunset: Thu, 01 Jan 2027 00:00:00 GMT
Link: <https://docs.liberusoftware.com/api/v1/deprecations/contacts-legacy>; rel="deprecation",
      <https://api.example.com/api/v2/crm/contacts>; rel="successor-version"
```

- `Deprecation` follows [RFC 9745](https://www.rfc-editor.org/rfc/rfc9745) (HTTP structured integer Unix timestamp `@<seconds>` or boolean `true`).
- `Sunset` follows [RFC 8594](https://www.rfc-editor.org/rfc/rfc8594) (IMF-fixdate HTTP date when removal occurs).
- `Link` follows [RFC 8288](https://www.rfc-editor.org/rfc/rfc8288) with `rel="deprecation"` and, when replaced, `rel="successor-version"`.
- Emit deprecation usage telemetry (credential/app ID, route, version) and record migration guidance in the changelog.

## 8. OpenAPI and contract registry

REST APIs use **OpenAPI 3.1.0** (`jsonSchemaDialect: https://json-schema.org/draft/2020-12/schema`).

- Every API module owns a validated fragment at `openapi/v1/{module}.yaml` with stable `operationId`s, explicit `additionalProperties: false` on request bodies, and reusable schemas under `components/`.
- Custom Liberu metadata extensions document ownership and runtime contracts on every operation:
  - `x-liberu-module`: owning module manifest name (e.g., `crm-contacts`)
  - `x-liberu-audience`: array of permitted audiences (`public`, `customer`, `partner`, `staff`, `management`, `service`)
  - `x-liberu-classification`: highest data sensitivity (`public`, `internal`, `personal`, `financial`, `confidential`, `secret`)
  - `x-liberu-idempotency`: `required`, `optional`, or `not-applicable`
  - `x-liberu-concurrency`: `etag-required`, `etag-optional`, or `none`
  - `x-liberu-rate-limit`: rate-limit policy class (`auth`, `read`, `write`, `bulk`, `webhook`)
- Canonical OpenAPI 3.1 fragment skeleton:

```yaml
openapi: 3.1.0
jsonSchemaDialect: https://json-schema.org/draft/2020-12/schema
info:
  title: Liberu Billing Invoices API
  version: 1.0.0
security:
  - bearerAuth: []
paths:
  /api/v1/billing/invoices/{invoice_id}/finalize:
    post:
      operationId: billing.invoices.finalize
      x-liberu-module: billing-invoices
      x-liberu-audience: [staff, service]
      x-liberu-classification: financial
      x-liberu-idempotency: required
      x-liberu-concurrency: etag-required
      x-liberu-rate-limit: write
      security:
        - bearerAuth: [billing.invoices.finalize]
      parameters:
        - $ref: '#/components/parameters/TeamIdHeader'
        - $ref: '#/components/parameters/IdempotencyKeyHeader'
        - $ref: '#/components/parameters/IfMatchHeader'
        - name: invoice_id
          in: path
          required: true
          schema:
            $ref: '#/components/schemas/Ulid'
      responses:
        '200':
          description: Invoice finalized.
          headers:
            ETag:
              $ref: '#/components/headers/ETag'
            X-Request-ID:
              $ref: '#/components/headers/RequestId'
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/InvoiceResponse'
        '409':
          $ref: '#/components/responses/ConflictProblem'
        '412':
          $ref: '#/components/responses/PreconditionFailedProblem'
        '422':
          $ref: '#/components/responses/ValidationProblem'
        '428':
          $ref: '#/components/responses/PreconditionRequiredProblem'
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
      bearerFormat: Sanctum / OAuth2
    oauth2Pkce:
      type: oauth2
      flows:
        authorizationCode:
          authorizationUrl: https://{host}/oauth/authorize
          tokenUrl: https://{host}/oauth/token
          scopes:
            billing.invoices.finalize: Finalize draft invoices
```

- **Aggregation & CI gates:** The application host bundles enabled module fragments into one canonical `openapi/v1/bundled.yaml` (e.g., via Redocly CLI), lints with Spectral/Redocly rulesets, fails on path/`operationId`/schema/security collisions, checks breaking changes against the latest released specification (e.g., `oasdiff breaking`), and verifies handler-to-schema parity in feature/contract tests.
- Public SDKs and typed clients are generated only from released specifications and pin their generator and spec version.

An API catalog records owner, repository, version, audience, data classification, scopes, SLO, dependencies, support status, and documentation URL.

## 9. Request conventions

### 9.1 Headers

Use as applicable:

| Header             | Direction | Purpose                                                                                       |
| ------------------ | --------- | --------------------------------------------------------------------------------------------- |
| `Authorization`    | Request   | `Bearer <token>` (Sanctum personal/device token, OAuth 2 access token, or service credential) |
| `X-Team-ID`        | Request   | Active workspace/team ULID for multi-team actors; **validated against trusted membership**    |
| `Accept`           | Request   | `application/json` (errors returned as `application/problem+json`)                            |
| `Content-Type`     | Request   | `application/json` (or `application/merge-patch+json` for RFC 7396 `PATCH` operations)        |
| `Idempotency-Key`  | Request   | Client-generated UUIDv4/ULID (1–255 printable ASCII) deduplicating retryable mutations        |
| `If-Match`         | Request   | Optimistic concurrency precondition matching the resource's current strong `ETag`             |
| `If-None-Match`    | Request   | Conditional read validation returning `304 Not Modified` when unchanged                       |
| `X-Correlation-ID` | Both      | Caller-supplied trace identifier (validated ASCII ≤ 128 chars; generated when missing/unsafe) |
| `X-Request-ID`     | Response  | Unique server-generated ULID request identifier returned on every response and error          |
| `Idempotency-Replayed` | Response | `true` when returning a stored response from a previously completed `Idempotency-Key`     |

Do not put secrets, access tokens, personal data, or mutable authorization context in URLs. General REST resource URLs omit tenant IDs and rely on validated `X-Team-ID` or token-bound workspace claims (see [TENANCY.md](TENANCY.md#api-contract)); only explicitly documented team-management endpoints (such as `/api/v1/teams/{team_id}`) carry a team resource ID in the path.

### 9.2 Dates and times

- Timestamps use RFC 3339/ISO 8601 strings with timezone; persisted instants are normally returned in UTC (`2026-08-01T12:00:00Z`).
- Date-only business values use `YYYY-MM-DD` and must not be coerced to midnight timestamps.
- Scheduled local time includes both local value and IANA timezone (`Europe/London`) when its meaning depends on locality.
- Durations use an explicitly documented unit (`_seconds`, `_ms`, `_days`) or ISO 8601 duration (`P30D`); never an ambiguous bare integer.

### 9.3 Money and quantities

Money is **never** a binary floating-point number. Domain logic and database columns persist exact **integer minor units** (`int` / `BIGINT` `amount_minor` + ISO-4217 uppercase 3-letter `currency`, per [PAYMENTS.md](PAYMENTS.md) and [PHP.md](../technologies/PHP.md)). On the HTTP JSON wire, serialize canonical `Money` objects with both human-exact decimal string and unambiguous integer minor units (or decimal string where a non-payment read schema explicitly omits `amount_minor`):

```json
{
  "amount": "125.50",
  "amount_minor": 12550,
  "currency": "GBP"
}
```

- Request DTOs accept either canonical `{ "amount": "125.50", "currency": "GBP" }` or `{ "amount_minor": 12550, "currency": "GBP" }` as declared in the endpoint's OpenAPI schema; if both are supplied, the server validates exact equivalence against the currency's ISO-4217 minor-unit scale (0, 2, or 3 decimals) and rejects mismatches with `422`.
- Financial responses identify authoritative transaction currency and, where relevant, snapshotted exchange rate (`rate` as decimal string) and conversion timestamp. Quantity, rate, percentage, tax, and measurement precision use explicit decimal strings or integer scaled units.

### 9.4 Null, omitted, and empty

- Omitted means not supplied/not requested.
- `null` means explicitly no value only where the schema permits `type: ["...", "null"]`.
- Empty string/list/object has its normal typed meaning and is not interchangeable with `null`.
- Partial `PATCH` updates use **JSON Merge Patch (`Content-Type: application/merge-patch+json`, [RFC 7396](https://www.rfc-editor.org/rfc/rfc7396))** by default: omitted fields are untouched, `null` clears nullable fields, and array fields replace in full. Endpoints requiring atomic array edits may explicitly declare JSON Patch (`application/json-patch+json`, RFC 6902).

## 10. Response conventions

### 10.1 Canonical resource and collection envelopes

Liberu REST endpoints use a **flat resource object under `data`** with top-level `links` and `meta` (do not nest ordinary resource fields inside a second `data.attributes` object unless an explicitly documented façade specifies JSON:API compatibility):

Single resource (`200 OK` / `201 Created`):

```json
{
  "data": {
    "id": "01J8Z4K5X9Q2M7N8P3R4S5T6V7",
    "type": "contact",
    "display_name": "Example Contact",
    "version": 12,
    "created_at": "2026-08-01T12:00:00Z",
    "updated_at": "2026-08-01T12:00:00Z"
  },
  "links": {
    "self": "/api/v1/crm/contacts/01J8Z4K5X9Q2M7N8P3R4S5T6V7"
  },
  "meta": {
    "request_id": "01J8Z4K9A1B2C3D4E5F6G7H8J9"
  }
}
```

Cursor-paginated collection (`200 OK`):

```json
{
  "data": [
    {
      "id": "01J8Z4K5X9Q2M7N8P3R4S5T6V7",
      "type": "contact",
      "display_name": "Example Contact",
      "created_at": "2026-08-01T12:00:00Z",
      "updated_at": "2026-08-01T12:00:00Z"
    }
  ],
  "links": {
    "self": "/api/v1/crm/contacts?page[size]=25",
    "first": "/api/v1/crm/contacts?page[size]=25",
    "next": "/api/v1/crm/contacts?page[size]=25&page[after]=eyJpZCI6IjAxSjh..." ,
    "prev": null
  },
  "meta": {
    "request_id": "01J8Z4K9A1B2C3D4E5F6G7H8J9",
    "per_page": 25,
    "next_cursor": "eyJpZCI6IjAxSjh...",
    "prev_cursor": null,
    "has_more": true
  }
}
```

A `204 No Content` response has no body. A `304 Not Modified` response has no body and retains `ETag` and `Cache-Control`.

### 10.2 Status codes

Use HTTP status semantics consistently:

| Code              | Meaning                                                                             |
| ----------------- | ----------------------------------------------------------------------------------- |
| `200`             | Successful query or synchronous command with a response body                        |
| `201`             | Resource created; include `Location` header pointing to the created resource        |
| `202`             | Accepted for asynchronous processing; include `Location` pointing to the operation    |
| `204`             | Successful action with no response body                                             |
| `304`             | Conditional `If-None-Match` matched; cached representation remains valid            |
| `400`             | Malformed JSON, invalid query syntax, or unsupported request semantics              |
| `401`             | Authentication missing, expired, or invalid (include `WWW-Authenticate: Bearer`)    |
| `403`             | Authenticated principal lacks required scope, team membership, or domain policy     |
| `404`             | Resource unavailable, including concealment policy for cross-tenant isolation       |
| `405`             | HTTP method not allowed for this route (include `Allow` header)                     |
| `406`             | Requested `Accept` media type cannot be produced                                    |
| `409`             | Invalid state transition, uniqueness collision, or idempotency key/payload conflict |
| `412`             | Conditional request `If-Match` ETag precondition failed (stale record version)      |
| `413`             | Request payload exceeds endpoint maximum byte limit                                 |
| `415`             | Unsupported `Content-Type` media type                                               |
| `422`             | Well-formed request failed field or domain validation                               |
| `428`             | Required concurrency precondition (`If-Match`) or `Idempotency-Key` omitted         |
| `429`             | Rate or quota limit exceeded (include `Retry-After` and `RateLimit` headers)        |
| `500`             | Unexpected platform failure                                                         |
| `502`/`503`/`504` | Upstream dependency error, service unavailable (with `Retry-After`), or timeout     |

Do not return `200` with an embedded error status.

## 11. Errors and validation

All `4xx` and `5xx` error responses use **Problem Details (`Content-Type: application/problem+json`, [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457))** with stable Liberu extension members:

```json
{
  "type": "https://docs.liberusoftware.com/problems/validation-failed",
  "title": "Validation failed",
  "status": 422,
  "detail": "One or more fields are invalid.",
  "instance": "/api/v1/crm/contacts",
  "request_id": "01J8Z4K9A1B2C3D4E5F6G7H8J9",
  "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736",
  "timestamp": "2026-08-01T12:00:00Z",
  "errors": [
    {
      "code": "invalid_email",
      "pointer": "/email",
      "message": "Enter a valid email address."
    }
  ]
}
```

### 11.1 Problem Details JSON Schema (2020-12)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://schemas.liberu.dev/api/v1/problem-details.schema.json",
  "type": "object",
  "required": ["type", "title", "status", "detail", "request_id"],
  "properties": {
    "type": { "type": "string", "format": "uri" },
    "title": { "type": "string", "minLength": 1 },
    "status": { "type": "integer", "minimum": 400, "maximum": 599 },
    "detail": { "type": "string" },
    "instance": { "type": "string" },
    "request_id": { "type": "string", "minLength": 1 },
    "trace_id": { "type": "string" },
    "timestamp": { "type": "string", "format": "date-time" },
    "retry_after": { "type": "integer", "minimum": 0 },
    "current_etag": { "type": "string" },
    "required_scopes": { "type": "array", "items": { "type": "string" } },
    "errors": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["code", "message"],
        "properties": {
          "code": { "type": "string", "pattern": "^[a-z0-9_]+$" },
          "pointer": { "type": "string" },
          "parameter": { "type": "string" },
          "header": { "type": "string" },
          "message": { "type": "string" }
        },
        "additionalProperties": false
      }
    }
  }
}
```

- Use RFC 6901 JSON Pointers (`pointer`) for JSON body fields including arrays (e.g., `/lines/0/quantity`), `parameter` for query/path errors, and `header` for header errors.

### 11.2 Canonical Problem `type` URI catalog

| Status | Canonical `type` URI (`https://docs.liberusoftware.com/problems/...`) | Standard extensions & notes |
| --- | --- | --- |
| `400` | `.../bad-request` | Malformed syntax or unparseable JSON |
| `401` | `.../unauthenticated` | Pair with `WWW-Authenticate: Bearer` |
| `403` | `.../forbidden` | Optional `required_scopes` when safe to disclose |
| `404` | `.../not-found` | Concealment-safe for unauthorized cross-tenant lookups |
| `405` | `.../method-not-allowed` | Pair with `Allow` header |
| `409` | `.../conflict` · `.../idempotency-conflict` · `.../idempotency-in-progress` | State transition, uniqueness, or key reuse mismatch |
| `412` | `.../precondition-failed` | Include `current_etag` when actor is authorized to read |
| `413` | `.../payload-too-large` | Payload exceeds documented byte cap |
| `415` | `.../unsupported-media-type` | Content-Type not supported by endpoint |
| `422` | `.../validation-failed` | Populates `errors[]` array |
| `428` | `.../precondition-required` | Missing required `If-Match` or `Idempotency-Key` |
| `429` | `.../rate-limit-exceeded` | Include `retry_after` and `Retry-After` / `RateLimit` headers |
| `500` | `.../internal-error` | Safe generic message; full diagnostics logged with `request_id` |
| `502`/`503`/`504` | `.../upstream-error` · `.../service-unavailable` · `.../gateway-timeout` | Include `retry_after` when transient |

- `type` and `code` are stable machine-readable contracts.
- `title`, `detail`, and `message` are safe for the intended audience and may be localized.
- Never expose stack traces, SQL, secret values, provider credentials, internal paths, or unauthorized record existence.
- Provider errors are translated into Liberu problem types; safe provider reference IDs may appear in metadata.
- Documentation lists causes, retry safety, remediation, and relevant status codes for every public error.

## 12. Querying collections

### Pagination

Cursor pagination is the default for changing or large collections:

```text
GET /api/v1/crm/contacts?page[size]=25&page[after]=CURSOR
GET /api/v1/crm/contacts?page[size]=25&page[before]=CURSOR
```

- Default `page[size]`: **25**; maximum `page[size]`: **100** (unless a narrower or wider cap is explicitly documented in the endpoint's OpenAPI fragment).
- Responses provide opaque `next_cursor` / `prev_cursor` tokens and `links.next` / `links.prev`.
- Offset pagination (`?page[number]=1&page[size]=25`) is permitted only for stable bounded reporting datasets where total counts (`meta.total`, `meta.last_page`) are explicitly required and query cost is bounded.

### Filtering, sorting, fields, and relationships

```text
?filter[status]=active
&filter[created_at][gte]=2026-01-01T00:00:00Z
&filter[tag][in]=vip,enterprise
&sort=-created_at,display_name
&fields[contact]=id,display_name,email
&include=owner,organization
```

- **Standard filter operators:** `eq` (default when omitted), `ne`, `gt`, `gte`, `lt`, `lte`, `in`, `nin`, `contains` (bounded prefix/indexed search only), `is_null` (`true`/`false`).
- **Sorting:** comma-separated allowlisted field names; leading `-` means descending (`DESC`), default is ascending (`ASC`). Always include a deterministic tie-breaker (`id`) internally.
- **Includes:** allowlisted relationship names, maximum depth **2** (`owner`, `invoice.lines`), embedded as nested resource objects under the parent item (or explicit summary DTOs); never expose unbounded graph expansion.
- **Strict parameter allowlisting:** unknown filter keys, operators, sort fields, sparse fields, or include paths fail with `422 Unprocessable Entity` (`code: unsupported_query_parameter`)—never silently ignore malformed filters that could broaden a result set.
- Authorization applies to included relationships and individual fields.
- Expensive queries have cost/rate controls and predictable limits.
- Full-text search uses the shared Search capability rather than ad hoc `LIKE '%...%'` SQL scans.

## 13. Authentication and credentials

| Client                     | Preferred mechanism                                                                          |
| -------------------------- | -------------------------------------------------------------------------------------------- |
| First-party Inertia web    | Server session cookie + CSRF token (`SameSite=Lax`, `HttpOnly`, `Secure`); no bearer token in `localStorage` |
| First-party SPA / BFF (Next.js / Nuxt) | Server-side BFF forwarding verified session/token, or Sanctum stateful SPA (`/sanctum/csrf-cookie` + `X-XSRF-TOKEN` + explicit `SANCTUM_STATEFUL_DOMAINS` + strict CORS origin allowlist) |
| First-party mobile / desktop | OAuth 2.0 Authorization Code + PKCE (`S256` required; `plain` forbidden) or revocable Sanctum device tokens stored in Keychain/Keystore/OS credential vault |
| Personal automation        | Revocable personal access token with explicit scopes and expiry policy                       |
| Marketplace/public app     | OAuth 2.0 Authorization Code + PKCE (`S256`) with refresh-token rotation and reuse-family revocation |
| Server-to-server           | OAuth 2.0 Client Credentials, workload identity, or short-lived service credential           |
| Incoming webhook           | Provider signature verification, timestamp/replay controls, and source policy                |
| Internal trusted service   | Service identity with mutual trust/short-lived credentials, never a shared user token        |

- **OAuth 2.0 / PKCE rules:** Enforce [RFC 7636](https://www.rfc-editor.org/rfc/rfc7636) `code_challenge_method=S256` on all public clients (reject `plain`); rotate refresh tokens on every use and revoke the entire token family upon replay detection; expose standard revocation ([RFC 7009](https://www.rfc-editor.org/rfc/rfc7009)) and, where needed, introspection ([RFC 7662](https://www.rfc-editor.org/rfc/rfc7662)).
- **Bearer challenges:** `401` responses include `WWW-Authenticate: Bearer realm="liberu-api", error="invalid_token"` per [RFC 6750](https://www.rfc-editor.org/rfc/rfc6750).
- **Sanctum middleware naming:** In Laravel hosts, use Sanctum's `ability:` middleware (any listed ability) or `abilities:` middleware (all listed abilities) intentionally and pair it with domain Policy enforcement—token abilities cap delegation but never replace policies.
- Tokens are displayed only once at creation, stored hashed (`SHA-256` or stronger), scoped, expiring, rotatable, and revocable.
- API keys in query strings are prohibited.
- Long-lived shared secrets are avoided; connector secrets use the shared encrypted credential store.
- Credential compromise, user/team removal, app uninstall, role loss, or tenant suspension revokes derived access promptly.
- Sensitive operations may require recent authentication, passkey/MFA step-up assurance, approval, or a dedicated high-risk scope.

## 14. Authorization, scopes, and tenancy

Authentication identifies a principal; it does not grant access by itself.

- OAuth/API scopes define the maximum delegated capability, using names such as `crm.contacts.read` and `billing.invoices.write`.
- Module policies also evaluate actor/service identity, team membership (`teams.id`), collaboration tier, brand/site, resource ownership, record state, field sensitivity, consent, and entitlement.
- Scopes are additive caps and never override a domain policy.
- **Multi-team context resolution:** Resolve workspace context from the token's bound team claim or, for multi-team actors, from the `X-Team-ID` header **validated against the authenticated user's active Jetstream `team_user` membership** (defaulting to `current_team_id` only when the endpoint explicitly allows it). A caller-supplied `X-Team-ID` header alone never grants access; non-member or invalid team IDs fail closed with `403`/`404`.
- Cross-tenant service operations require a dedicated service identity, explicit scope, allowlisted tenants/purpose, and enhanced audit.
- List, search, include, export, aggregate, and error paths must not leak inaccessible records or counts.
- Marketplace app installation grants requested scopes only after an authorized administrator reviews purpose and data access.

## 15. Idempotency, concurrency, and transactions

### Idempotency

Require `Idempotency-Key` (aligned with [IETF `draft-ietf-httpapi-idempotency-key-header`](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/)) for retryable or high-impact `POST` commands such as orders, payments, refunds, provisioning, imports, and bulk communications. Missing required keys return `428 Precondition Required`.

- **Key format:** client-generated UUIDv4 or ULID (1–255 printable ASCII characters).
- **Storage scope & fingerprint:** key uniqueness is scoped to `(team_id, principal_id, http_method, route_template, idempotency_key)` and stores the canonical `SHA-256` digest of `(method + normalized_path + sorted_query + canonical_json_body)`.
- **Retention:** minimum **24 hours** (longer for financial/payment/settlement operations as defined by the owning module).
- **Replay behavior:** repeating the same key with the same fingerprint returns the original status code, headers, and body plus `Idempotency-Replayed: true`. Cache `2xx` and deterministic domain `4xx` outcomes; **never cache** `5xx`, `401`, `403`, or `429` transient failures.
- **Mismatch conflict:** reusing a key with a different request fingerprint returns `409 Conflict` (`type: .../problems/idempotency-conflict`).
- **In-flight collision:** if the original request is still executing, return `409 Conflict` (`type: .../problems/idempotency-in-progress`) with a `Retry-After` hint (e.g., `1`–`5` seconds).
- Provider idempotency keys derive deterministically from the Liberu operation ID without exposing provider semantics.

### Optimistic concurrency

Mutable resources return a strong `ETag` header (RFC 9110 §8.8.3, e.g., `ETag: "v12-01J8Z4K5"`) and a `version` attribute.

- Concurrency-sensitive `PUT`, `PATCH`, `DELETE`, and transition `POST` commands require `If-Match`.
- Missing required `If-Match` returns `428 Precondition Required` (`type: .../problems/precondition-required`).
- Stale `If-Match` returns `412 Precondition Failed` (`type: .../problems/precondition-failed`) including `current_etag` (when authorized) so clients can reload and merge safely without silent overwrite.

### Transactions

One module enforces its local invariants atomically. Cross-module workflows use commands/events and sagas with compensation; they do not attempt distributed database transactions or mutate several private schemas in one controller.

## 16. Asynchronous and bulk operations

Slow, bulk, or provider-dependent work returns `202 Accepted` with `Location: /api/v1/operations/{operation_id}`, an optional polling hint `Retry-After: 2`, and the canonical `Operation` resource:

```json
{
  "data": {
    "id": "01J8Z4K5X9Q2M7N8P3R4S5T6V7",
    "type": "operation",
    "operation_id": "billing.invoices.bulk_finalize",
    "status": "queued",
    "subject": {
      "type": "invoice_batch",
      "id": "01J8Z4J0000000000000000000"
    },
    "progress": {
      "percent": 0,
      "processed": 0,
      "total": 40,
      "stage": "queued"
    },
    "cancellable": true,
    "result_url": null,
    "error": null,
    "created_at": "2026-08-01T12:00:00Z",
    "started_at": null,
    "completed_at": null,
    "expires_at": "2026-08-08T12:00:00Z"
  },
  "links": {
    "self": "/api/v1/operations/01J8Z4K5X9Q2M7N8P3R4S5T6V7",
    "cancel": "/api/v1/operations/01J8Z4K5X9Q2M7N8P3R4S5T6V7/cancel"
  },
  "meta": {
    "request_id": "01J8Z4K9A1B2C3D4E5F6G7H8J9"
  }
}
```

- **Canonical states:** `queued`, `running`, `awaiting_approval`, `succeeded`, `partially_succeeded`, `failed`, `cancelled`. (When `status` is `failed` or `partially_succeeded`, `error` embeds an RFC 9457 Problem Details object or summary.)
- **Polling & cancellation:** `GET /api/v1/operations/{operation_id}` and `POST /api/v1/operations/{operation_id}/cancel` enforce the same actor/team policy as the initiating command.
- **Bulk item outcomes:** Bulk operations enforce a documented `max_items` cap (default ≤ 100 per synchronous request, ≤ 1,000 per async batch), accept per-item client correlation IDs, support `dry_run: true` where material, and return per-item results (`[{ "item_id", "status", "resource_id", "error" }]`) for partial-failure recovery.

## 17. Rate limits, quotas, and abuse protection

- Apply limits by credential, user/service, team/tenant, app, endpoint/cost class, provider, and network risk as appropriate.
- Emit standardized IETF rate-limit headers ([`draft-ietf-httpapi-ratelimit-headers`](https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/)) on rate-limited responses, plus `Retry-After` (RFC 9110 §10.2.3, integer seconds) on `429 Too Many Requests`:

```http
HTTP/1.1 429 Too Many Requests
Content-Type: application/problem+json
Retry-After: 42
RateLimit-Policy: "write";q=60;w=60
RateLimit: "write";r=0;t=42
X-RateLimit-Limit: 60
X-RateLimit-Remaining: 0
X-RateLimit-Reset: 1785499242
```

- `X-RateLimit-*` compatibility headers may accompany `RateLimit` / `RateLimit-Policy` for legacy clients; `Retry-After` is mandatory on every `429` and `503`.
- Standard policy classes: `auth` (strict burst + lockout), `read` (higher sustained), `write` (moderate + idempotency), `bulk` (low concurrency + cost weight), `webhook` (per-source bounded burst).
- Separate short burst limits from sustained quotas and commercial usage entitlements.
- Expensive search, export, AI, media, messaging, and bulk endpoints use cost-aware limits.
- Do not reveal other tenants' usage or capacity.
- Marketplace apps receive documented default limits and a governed review process for increases.
- Authentication, forms, webhooks, uploads, and public endpoints also use enumeration, spam, replay, and resource-exhaustion controls.

## 18. Caching and conditional requests

- Public/read APIs declare cacheability, freshness, Vary behavior, and invalidation ownership.
- Private/customer data defaults to non-shared caching and uses correct `Cache-Control` directives.
- Use ETag/`If-None-Match` or last-modified validators for stable resources where beneficial.
- Never cache authorization results or tenant responses under keys missing relevant context.
- Module events invalidate tagged caches/read models after commit.

## 19. Module API design

Each module API specification states:

- its one matching independent domain module, audiences, resources, actions, exclusions, and source-of-truth boundaries;
- package and route prefix;
- required foundation modules and optional integrations;
- resource schemas, field classification, relationships, state machines, invariants, and permissions;
- query/filter/sort/include limits;
- commands, events, webhooks, asynchronous operations, and idempotency policy;
- errors, rate limits, SLO, telemetry, retention, and compatibility;
- examples and tests for allowed, denied, invalid, duplicate, stale, concurrent, and failed-provider paths.

The specification includes an audience-to-operation matrix covering public, customer, partner, staff, management, internal-service, or other required API access. Every declared operation maps to a controller/handler and OpenAPI operation in this package, or to an explicit approved exclusion. No row may map to another independent module's implementation.

API resource classes map domain DTOs/read models to the wire contract. They must not serialize Eloquent models automatically or expose columns merely because they exist.

## 20. Application and project APIs

Each `project-{product}-laravel-api` repository is being introduced as that product’s independently deployable HTTP backend for Next.js (`-next-react`), Nuxt (`-nuxt-vue`), React Native (`-mobile-react`), Flutter (`-mobile-flutter`), Dart mobile (`-dart-mobile`), and Dart desktop (`-dart-desktop`) clients. It is an application composition root: reusable `module-*-api` adapters retain their one-domain ownership. See the [backend/client guide](../guides/LARAVEL-API-BACKENDS.md) and [repository map](../projects/REPOSITORIES.md#laravel-applications).

| Client surface | Host repository pattern | Module adapter pattern | Authentication & transport contract |
| --- | --- | --- | --- |
| Next.js React | `project-{product}-next-react` | `module-{capability}-nextjs` | Server-only `API_BASE_URL` (BFF cookie session or Sanctum SPA); `cache: 'no-store'` default for private reads |
| Nuxt 4 Vue | `project-{product}-nuxt-vue` | `module-{capability}-nuxt` | Nitro `runtimeConfig.apiBase` (BFF or Sanctum SPA); actor/tenant-scoped `useFetch` keys and `$fetch` commands |
| React Native Expo | `project-{product}-mobile-react` | `module-{capability}-react-native` | `EXPO_PUBLIC_API_BASE_URL`; OAuth 2 PKCE or Sanctum token in Keychain/Keystore (`expo-secure-store`); idempotent retries |
| Flutter mobile | `project-{product}-mobile-flutter` | `module-{capability}-flutter` | `--dart-define=API_BASE_URL`; typed Dart DTOs, platform-secure credentials, and account-isolated offline drafts |
| Dart mobile | `project-{product}-dart-mobile` | `module-{capability}-dart-mobile` | Independent mobile host/release consuming the same versioned `/api/v1` contract |
| Dart desktop | `project-{product}-dart-desktop` | `module-{capability}-dart-desktop` | Independent Linux/macOS/Windows desktop host with multi-window concurrency and authorized print/export |

A repository-based application composes module APIs through a deliberate API manifest.

1. Select enabled API packages and supported versions, keeping `/modules` committed alongside `composer.lock`.
2. Resolve path, schema, operation-ID, scope, permission, and event collisions in CI.
3. Expose only product-relevant operations; hide module administration/private endpoints.
4. Apply the application's organization/site/brand, entitlement, and rate-limit policy.
5. Publish one aggregated OpenAPI 3.1 document and developer portal.
6. Run cross-module workflow and backward-compatibility tests.
7. Version the application contract independently from internal package versions.

Applications may add façade endpoints/read models for an end-to-end workflow, but the façade delegates writes to owning module actions and documents partial/asynchronous outcomes. It must not become a second source of truth.

## 21. Connector architecture

A connector is an independent provider-adapter module implementing a provider-neutral Liberu contract:

```text
Product module -> Capability contract/core <- Provider connector -> External API
```

The connector owns:

- provider authentication, consent, credential refresh/rotation, and connection health;
- capability discovery and unsupported-feature behavior;
- provider-to-Liberu field/status/identifier mapping and anti-corruption translation;
- external identifiers and webhook receipts in connector-owned storage;
- provider API versions, SDK/client, pagination, rate limits, timeouts, retries, and circuit breaking;
- incremental sync cursors/checkpoints, backfill, conflict policy, replay, and reconciliation;
- sandbox/test mode, fixtures/fakes, redacted request diagnostics, metrics, and runbooks.

Product modules never branch on provider name or store provider payloads/identifiers in their core tables.

### Sync modes

| Mode                | Use                                                                             |
| ------------------- | ------------------------------------------------------------------------------- |
| Webhook-first       | Near-real-time provider facts, followed by queued processing and reconciliation |
| Incremental pull    | Provider changes obtained through cursor/watermark                              |
| Outbound push       | Liberu changes delivered with idempotency and provider result tracking          |
| Full reconciliation | Periodic comparison to detect missing, duplicate, stale, or divergent records   |
| Backfill/import     | Bounded historical load with dry run, mapping, progress, and sign-off           |

Every connector defines its source-of-truth and conflict policy per field/object. “Last write wins” is not an acceptable undocumented default.

## 22. Incoming provider webhooks

1. Resolve connector/tenant using a trusted endpoint/credential mapping.
2. Read the raw body with bounded size and required headers.
3. Verify signature, timestamp, source policy, and replay window before parsing side effects.
4. Persist a connector-owned receipt containing provider event ID/type/version, hash, received time, verification result, and safe metadata.
5. Return promptly according to provider requirements.
6. Process asynchronously, deduplicate, map to domain commands/events, and record outcome.
7. Retry transient failures; quarantine permanent/unknown events for operator review.
8. Reconcile periodically because webhook delivery alone is not authoritative.

Unknown event types are retained safely and reported, not treated as successful domain processing. Logs never contain secrets or uncontrolled full payloads.

## 23. Outgoing Liberu webhooks

Outgoing webhooks implement the **[Standard Webhooks](https://www.standardwebhooks.com/) wire protocol**:

- **Required headers:**
  - `webhook-id`: unique delivery/event ULID (`msg_01J8Z4K5...`)
  - `webhook-timestamp`: integer Unix epoch seconds when the attempt was signed
  - `webhook-signature`: space-delimited versioned HMAC-SHA256 signatures (`v1,<base64(HMAC-SHA256(secret, "{webhook-id}.{webhook-timestamp}.{raw_body}"))>`); during secret rotation overlap, include signatures for both active and retiring secrets.
- **Verification & replay protection:** Consumers verify at least one signature using constant-time comparison and reject timestamps outside a **±300-second (5-minute)** tolerance window.
- **Canonical outgoing JSON envelope:**

```json
{
  "event_id": "evt_01J8Z4K5X9Q2M7N8P3R4S5T6V7",
  "delivery_id": "msg_01J8Z4K9A1B2C3D4E5F6G7H8J9",
  "type": "billing.invoice.finalized",
  "api_version": "v1",
  "occurred_at": "2026-08-01T12:00:00Z",
  "team_id": "01J8Z000000000000000000000",
  "data": {
    "id": "01J8Z4J0000000000000000000",
    "type": "invoice"
  }
}
```

- **Delivery & resilience policy:**
  - Subscribers choose versioned event types and an HTTPS endpoint validated against egress/SSRF rules (blocking loopback, link-local, RFC 1918 private networks, and cloud metadata IPs).
  - Deliver after source transaction commit through an outbox/queue with a **10-second** request timeout (no automatic redirects to unverified hosts).
  - Retry transient failures (`5xx`, `408`, `429`, timeouts) with bounded exponential backoff + jitter (e.g., 1m, 5m, 30m, 2h, 6h, 12h, 24h up to 72h max); treat non-408/429 `4xx` responses as permanent delivery errors unless configured otherwise.
  - Expose attempts, status, safe response summary, next attempt, replay, pause, and disable controls; auto-disable endpoints after consecutive failures over the configured circuit-breaker window (e.g., 7 days / 100% failure) and notify workspace owners.
  - Preserve event ordering only where explicitly guaranteed; consumers must otherwise deduplicate by `event_id`/`delivery_id` and tolerate reordering.
  - Support secret rotation overlap and test deliveries.

Webhook documentation includes signature-verification examples (PHP, TypeScript, Rust, Go) and warns consumers to deduplicate by event/delivery ID.

## 24. Marketplace apps

Marketplace apps use a signed/versioned manifest declaring:

- app/publisher identity, support/security contacts, category, versions, regions, and compatibility;
- OAuth redirect/logout/uninstall URLs and allowed domains;
- requested API scopes with plain-language purpose;
- subscribed webhook event types and endpoint requirements;
- data categories accessed/stored, retention/deletion, subprocessors, residency, and privacy links;
- rate/usage needs, pricing/entitlement references, configuration schema, and health endpoint;
- installation, update, suspension, uninstall, export, and cleanup behavior.

### Lifecycle

1. Publisher verification and automated/manual security review.
2. Administrator reviews scopes, data, webhooks, pricing, and tenant/site applicability.
3. OAuth/credential setup uses state, PKCE where applicable, exact redirect matching, and secret storage.
4. Installation records app version, grants, actor, tenant/site, config, webhooks, and acceptance.
5. Runtime calls are scoped, rate-limited, audited, monitored, and attributable to app/service identity.
6. Scope/version changes require review and re-consent when access expands.
7. Suspension immediately blocks credentials and deliveries without destroying evidence.
8. Uninstall revokes tokens/secrets/webhooks, stops jobs, exports/deletes data according to policy, and preserves required audit/billing records.

Apps cannot receive super-admin equivalents, bypass module policies, access private database tables, inject arbitrary server code, or retain access after uninstall.

## 25. Automation connector actions and triggers

Marketplace connectors may expose typed Automation triggers, actions, and searches.

- Inputs/outputs use versioned JSON schemas and the provider-neutral domain vocabulary.
- Actions declare side effects, required scopes, idempotency, timeout, retry safety, cost/usage, approval risk, and test mode.
- Triggers declare delivery guarantee, deduplication key, replay/backfill support, ordering, and filters.
- Secrets are referenced by connection ID, never accepted as ordinary workflow input.
- High-risk financial, contractual, outreach, publication, access, or infrastructure actions require policy-based approval.
- Connector failure produces a recoverable workflow state, not silent completion.

## 26. Security and privacy

- HTTPS is required; approved modern TLS and security headers apply at the edge.
- Validate structure, content type, encoding, size, values, and domain invariants at every boundary.
- Prevent injection, mass assignment, broken object/field authorization, SSRF, unsafe redirects, path traversal, deserialization abuse, file attacks, replay, and credential leakage.
- Use strict outbound destination allowlists/DNS/IP checks for user-configured callbacks and webhooks.
- Redact tokens, cookies, authorization headers, personal data, payment data, message bodies, files, and provider payloads from normal logs.
- Apply purpose, consent, minimization, field-level access, retention, export, deletion, legal hold, residency, and audit requirements.
- Return consistent timing/messages where identity or resource enumeration is a risk.
- Threat-model public, authentication, payment, file, webhook, automation, AI, infrastructure, and marketplace APIs before production.
- Maintain dependency/SBOM, vulnerability scanning, credential rotation, incident response, and supported-version policy.

## 27. Observability and SLOs

Every API records safe structured telemetry for:

- request/correlation ID, API/module/operation/version, tenant/site, principal/app identity, status, latency, and response size;
- authentication/authorization outcome without secret/token content;
- rate-limit/quota decision;
- idempotency replay/conflict and concurrency failure;
- queued operation, webhook delivery, connector call, retry, circuit state, and reconciliation;
- dependency latency/error and normalized provider code;
- business outcome metrics defined by the owning module.

Define availability, latency, error-rate, freshness, and processing-time objectives by API class. Alerts must distinguish platform defects, client errors, abusive traffic, provider outages, credential expiry, backlog, and data drift.

## 28. Testing and quality gates

Required tests include:

- one-to-one boundary tests proving the API package presents exactly its matching independent domain module and contains no other module's controllers, resources, routes, schemas, or operations;
- audience-to-operation matrix tests proving all declared API surfaces are implemented and exposed only through their intended authentication, scope, policy, tenant, and rate-limit rules;
- OpenAPI/schema linting, examples, implementation drift, and breaking-change detection;
- authentication, scope, policy, tenant/site/field authorization, entitlement, and concealment;
- validation/property tests for identifiers, money, dates, enums, pagination, filtering, and state transitions;
- idempotency replay/conflict/in-progress behavior and concurrent ETag writes;
- rate limits, quotas, payload limits, timeouts, retries, cancellation, and partial failure;
- webhook signatures, rotation, timestamp/replay, duplicates, ordering, unknown events, and replay;
- connector contract suites, sandbox/fakes, mapping, cursors, backfill, outage, and reconciliation;
- marketplace install, consent, scope escalation, suspension, uninstall, cleanup, and audit;
- performance/load tests for critical endpoints and abusive query patterns;
- security tests derived from the API threat model;
- SDK generation/compile/smoke tests against the released specification.

Each API repository generates coverage in CI as required by `MODULES.md` and documents meaningful untested risk. Application CI runs representative end-to-end workflows across composed module APIs.

## 29. Documentation and developer experience

Every public API README/developer portal provides:

- purpose, audience, base URL, environments, current/supported versions, and status;
- authentication setup and least-privilege scope examples;
- copyable request/response/error examples using non-sensitive sample data;
- resource/action descriptions, pagination/filtering, idempotency, concurrency, rate limits, and async behavior;
- webhook verification, retries, replay, and event catalog;
- connector/provider capabilities, limitations, sandbox, mappings, and reconciliation;
- changelog, deprecations, migration guides, SLO/support, status, security reporting, and SDK links.

Examples run in CI or contract tests where practical. Do not publish working secrets, production IDs, or curl commands that disable TLS verification.

## 30. Implementation sequence

1. Identify the owning module, consumers, data classification, resources/actions, exclusions, and source of truth.
2. Decide whether the surface belongs in a module API package, application façade, connector, webhook, or internal PHP contract.
3. Write an ADR for protocol, version, authentication, scopes, tenancy, idempotency, async behavior, events, and compatibility.
4. Define OpenAPI/event schemas, examples, errors, permissions, limits, and operation IDs before controllers.
5. Implement domain actions/queries and policies independently of HTTP/provider transport.
6. Implement request validation and resource mapping without automatic model serialization or mass assignment.
7. Add idempotency, ETags, operations, outbox/inbox, audit, telemetry, and rate limits as required.
8. For connectors, implement credential, mapping, webhook, cursor, retry, circuit, test, and reconciliation behavior.
9. Add contract, authorization, tenant, failure, compatibility, security, performance, and breaking-change tests.
10. Aggregate into the host application manifest/specification and run cross-module workflow tests.
11. Publish README/developer docs, generated spec/SDK, changelog, runbook, dashboards, and alerts.
12. Release behind controlled enablement, monitor adoption/errors, and rehearse rollback/deprecation.

## 31. Definition of done

An API is ready when:

- its GitHub repository (`module-{independent-module-name}-api`), Composer identity (`liberusoftware/{independent-module-name}-api`, or preserved legacy manifest), and one-to-one ownership match exactly one independent domain module and contain no other independent module's API logic;
- its audience-to-operation matrix is complete and enforced in CI;
- its owner, audience, contract, source-of-truth boundary, version, scopes, and exclusions are approved;
- OpenAPI/event schemas, implementation, examples, SDKs, and documentation agree;
- authentication, authorization, tenant/field isolation, consent, limits, and audit hold on every path;
- writes are idempotent/concurrency-safe where needed and long work is recoverable;
- connectors isolate provider semantics and support test mode, retries, replay, and reconciliation;
- marketplace install, scope change, suspension, and uninstall are governed;
- errors are stable and safe; telemetry contains no secrets or uncontrolled sensitive data;
- compatibility, contract, failure, security, performance, and application-composition tests pass;
- SLOs, dashboards, alerts, runbooks, changelog, migration/deprecation guidance, README, and coverage evidence exist.

## 32. GitHub issue mapping

Create one API epic for each independent domain module requiring API access, plus separate epics for application façades and connectors. Recommended child issues:

1. Matching domain-module ownership, audience-to-operation matrix, threat/data assessment, and API ADR.
2. OpenAPI/event schemas, examples, scopes, permissions, and breaking-change baseline.
3. Domain actions/queries, policies, and resource mapping.
4. Authentication, tenancy, idempotency, concurrency, rate limits, and operations.
5. Connector/webhook/marketplace lifecycle where applicable.
6. Contract, security, failure, performance, compatibility, and composition tests.
7. Aggregated specification, generated SDK, developer docs, README, and migration guide.
8. Telemetry, SLO, dashboards, alerts, reconciliation, and operational runbook.

Each issue states owning repository/package, dependencies, routes/operations/events, acceptance criteria, test evidence, data/security concerns, observability, compatibility, and explicit exclusions.
