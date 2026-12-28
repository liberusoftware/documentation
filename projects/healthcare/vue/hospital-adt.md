# Liberu Health Laravel Inertia 3 + Vue 3: Hospital ADT, Wards & Bed Management

- **Host repository:** [`project-healthcare-laravel-inertia-vue`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-vue)
- **Authoritative specs:** [Feature](../features/hospital-adt.md) · [Core](../core/hospital-adt.md) · [API](../api/hospital-adt.md)

## Inertia 3 + Vue 3 Specification
- **SFCs & Composables:** `<script setup lang="ts">` pages and typed composables consuming server-allowlisted props for `admissions, transfers, discharges, wards, beds, bed_allocations`.
- **Forms & Concurrency:** Inertia `useForm` with `Idempotency-Key`, `422` field error binding, and `409`/`412` conflict resolution prompts.
- **Accessibility & PHI Guard:** Loading/empty/`403` states, WCAG 2.2 AA focus management, and zero PHI in URLs, analytics, or `localStorage`.
- **Safety:** Atomic bed allocation/transfer transactions; prevent orphaned active admissions or conflicting bed assignments.
