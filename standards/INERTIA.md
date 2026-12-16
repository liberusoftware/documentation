# Inertia 3 standard

Inertia is the bridge between server-side routing/controllers and React, Vue, or Svelte page components. It is not a domain layer or client-side authorization system. Liberu targets Inertia 3 across **three full-stack server runtimes**: PHP Laravel (`inertiajs/inertia-laravel`), [Laravel Rust](LARAVEL-RUST.md), and [Laravel Go](LARAVEL-GO.md)—all sharing the exact same Inertia 3 React 19.2 (`@inertiajs/react`) and Vue 3 (`@inertiajs/vue3`) frontend contracts, components, Vite pipeline, and theme tokens.

## Rules

- The server host (PHP Laravel, Laravel Rust, or Laravel Go) owns routes, middleware, authorization, validation, redirects, shared props, and error semantics.
- Pages receive explicit, minimal props; never serialize secrets, private models, unnecessary personal data, or protected data into public caches.
- Use named routes, `Link`, `router`, forms, partial reloads, deferred props, remembered state, and progress indicators according to the freshness and failure semantics of the feature.
- Preserve CSRF, session authentication, team/tenant context, correlation IDs, idempotency keys, pagination, and concurrency headers.
- Keep page resolution and SSR configuration application-owned; packages expose explicit pages and public exports without global discovery collisions.
- Test full redirects (`303 See Other` after `PUT`/`PATCH`/`DELETE`), validation errors, authorization denial, stale data, partial reloads, SSR hydration, navigation, accessibility, and asset builds.

## Official references

[Inertia documentation](https://inertiajs.com/docs/v3/getting-started) · [Laravel adapter](https://inertiajs.com/docs/v3/installation/server-side) · [React adapter](https://inertiajs.com/docs/v3/installation/react) · [Vue adapter](https://inertiajs.com/docs/v3/installation/vue) · [Inertia GitHub](https://github.com/inertiajs/inertia)

## Public domain boundary and API transport

Inertia controllers/handlers in Laravel PHP, Laravel Rust, and Laravel Go invoke public domain actions/queries directly in-process (or a deliberate API adapter where documented) and return an Inertia page or redirect. A bare REST JSON response is a separate transport contract. Share domain behavior and framework-independent UI while preserving Inertia form/visit semantics and Next.js routing/session/server-client boundaries. See the [presentation guide](../architecture/PRESENTATION.md).

## Step-by-step implementation

Use the [Inertia skeleton, implementation and release guide](../guides/presentation/INERTIA.md) with the [shared foundation steps](../guides/presentation/README.md). For Rust and Go full-stack hosts reusing this Inertia frontend, also follow [LARAVEL-RUST.md](../guides/presentation/LARAVEL-RUST.md) and [LARAVEL-GO.md](../guides/presentation/LARAVEL-GO.md).
