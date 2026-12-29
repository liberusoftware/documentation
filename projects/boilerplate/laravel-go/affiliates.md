# Affiliates and Partner Programs — Laravel Go adapter

<!-- layer-implementation-plan:start -->
## Source-backed domain contract and adapter status

**Domain module:** `affiliates`
**Host repository:** [`project-boilerplate-laravel-go`](https://github.com/liberusoftware/project-boilerplate-laravel-go)
**Capability module package:** `module-affiliates-laravel-go` (`github.com/liberusoftware/module-affiliates-laravel-go`)
**Host source status:** Shared Boilerplate source scaffold exists; this is not product-specific module implementation evidence.

The domain evidence below is observed in the pinned Laravel/PHP source mapping. It defines the behavior the adapter must preserve; it does not claim that this Rust, Go or Dart adapter already implements that behavior.

### Declared capability scope

- **Affiliate program and commission tier rules**
- **Partner applications, KYC/tax readiness, and approval**
- **Tracking links, campaign parameters, and promo codes**
- **Authoritative conversion ingestion and hold ledger**
- **Automated refund, cancellation, and dispute clawbacks**
- **Self-referral, velocity, and fraud screening**
- **Payout approval batches and settlement handoff**

### Adapter boundary

net/http/Chi/pgx backend; publish the approved OpenAPI /api/v1 contract and reuse only supported presentation boundaries.

Do not infer routes, DTO fields, database tables, screens or state transitions from the capability label. Derive transport fields from the versioned API schema and map only to observed domain actions, queries, policies and invariants. Where the source mapping has no evidence, record a proposed design separately and label it as proposed.

### Required implementation and verification evidence

- Pin the host and capability-module repository commit SHAs and list concrete source entry points.
- Record request/response DTOs, validation, authorization, tenant context, idempotency, concurrency and error mappings.
- Link capability-specific handlers/screens, repositories/services and tests; a manifest, registration constant or generated README is not implementation evidence.
- Demonstrate contract, authorization, tenant-isolation, failure/retry, migration and end-to-end tests, with successful build/test logs.
- Document configuration, secrets, observability, deployment, rollback and supported platform/runtime versions.

### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.
<!-- layer-implementation-plan:end -->
