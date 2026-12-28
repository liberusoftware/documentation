# Liberu Health Laravel Inertia 3 + Vue 3: Tenancy, Organisations & Locations

- **Host repository:** [`project-healthcare-laravel-inertia-vue`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-vue)
- **Authoritative specs:** [Feature](../features/tenancy-organisations.md) · [Core](../core/tenancy-organisations.md) · [API](../api/tenancy-organisations.md)

## Inertia 3 + Vue 3 Specification
- **SFCs & Composables:** `<script setup lang="ts">` pages and typed composables consuming server-allowlisted props for `tenants, organisations, sites, departments, locations, care_teams, memberships`.
- **Forms & Concurrency:** Inertia `useForm` with `Idempotency-Key`, `422` field error binding, and `409`/`412` conflict resolution prompts.
- **Accessibility & PHI Guard:** Loading/empty/`403` states, WCAG 2.2 AA focus management, and zero PHI in URLs, analytics, or `localStorage`.
- **Safety:** Fail-closed server-side tenant/site context resolution; PostgreSQL RLS defense-in-depth; cross-tenant lookups return 404.
