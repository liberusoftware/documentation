# SOCIAL NETWORK — Laravel Rust adapter

**Status:** Adapter planning index. This page does not assert that a product-specific host repository or feature adapter has been implemented.

## Ownership

This host is an optional full-stack backend alternative for the social-network product. It must preserve the product's domain ownership, tenant isolation, authorization, audit, transaction and event invariants. It must not silently claim feature parity with the Laravel PHP host.

## Implementation references

- [Product scope](../SOCIAL-NETWORK.md)
- [Laravel Rust standard](../../../standards/LARAVEL-RUST.md)
- [Shared Laravel Rust wayfinder](../../wayfinders/laravel-rust.md)
- [API architecture](../../../architecture/API.md)
- [Presentation architecture](../../../architecture/PRESENTATION.md)

## Required delivery evidence

Before marking this layer implemented, record the actual repository and commit, build/runtime versions, database and migration strategy, authentication and tenant-resolution behavior, API/OpenAPI conformance, authorization tests, idempotency/concurrency behavior, outbox/retry semantics, observability, deployment and rollback runbooks, and security review. A provisioned repository or generated index alone is not evidence of working operations.

Keep domain rules in the shared product contracts and prove parity with contract tests. Document unsupported capabilities explicitly rather than returning placeholder success responses.
