# Liberu Banking Laravel Inertia 3 + Vue 3: Core Double-Entry Ledger & Balances

- **Host repository:** [`project-banking-laravel-inertia-vue`](https://github.com/liberusoftware/project-banking-laravel-inertia-vue)
- **Specs:** [Feature](../features/double-entry-ledger.md) · [Core](../core/double-entry-ledger.md) · [API](../api/double-entry-ledger.md)

## Inertia 3 + Vue 3 Specification
- **SFCs & Composables:** `<script setup lang="ts">` components with typed Inertia `PageProps` and reusable composables for `/api/v1/banking/ledger` state.
- **Forms & Concurrency:** Inertia `useForm` with `Idempotency-Key`, `422` field error binding, and `409`/`412` optimistic conflict recovery banners.
- **States & Accessibility:** Loading/empty/denied (`403`) states, WCAG 2.2 AA focus management, and strict exclusion of PII/secrets from client-side URLs and storage.
