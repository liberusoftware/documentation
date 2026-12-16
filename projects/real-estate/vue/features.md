# Real Estate: features source index reference

<!-- documentation-kind: source-index -->

**Classification: source navigation/tooling, not an independent product capability.** Feature specification navigation index.

This page was previously generated from the source directory `modules/features`. That directory does not establish a canonical domain owner or a separately installable module. Do not create Composer/npm/pub presentation packages for the index or cache itself.

Use the [actual capability specifications](../features/README.md), [core owners](../core/README.md), [API adapters](../api/README.md) and [project scope](../README.md) to select real packages. The [presentation catalog](../../../modules/skeletons/README.md) lists capability repositories across the requested layers.

Filament and Livewire are presentation boundaries; API and feature indexes are navigation. Local code-analysis caches are development artifacts. Keep those roles separate from business ownership and package identity.

<!-- inertia-transport:start -->
### Inertia transport boundary

Use backend-owned Inertia page/command routes for visits and forms — served either by Laravel PHP, or by the **Laravel Go** (`net/http`/Chi/pgx) or **Laravel Rust** (Axum/Tokio/SQLx) full-stack backends that replace Laravel PHP while directly reusing these exact React/Vue Inertia frontend modules. The backend handler invokes the module's public application actions in the same host (or uses a deliberate API adapter), then returns an Inertia page/redirect response. A bare REST JSON resource response is not an Inertia page. Keep authoritative domain authorization and validation in the owning backend boundary for every path.

Independent API consumers and Next.js use their reviewed HTTP/session integration against `project-{product}-laravel-api` (or `/api/v1` parity on Laravel Go / Laravel Rust). Share DTOs and framework-independent UI primitives; keep Inertia page props, visits, form errors and redirects in the Inertia wrapper. Do not introduce loopback HTTP solely to reuse a public action inside the same host.

See the [Inertia standard](../../../standards/INERTIA.md), [Laravel Go standard](../../../standards/LARAVEL-GO.md), [Laravel Rust standard](../../../standards/LARAVEL-RUST.md), [request lifecycle](https://inertiajs.com/docs/v3/core-concepts/how-it-works) and [redirect behavior](https://inertiajs.com/docs/v3/the-basics/redirects).
<!-- inertia-transport:end -->
