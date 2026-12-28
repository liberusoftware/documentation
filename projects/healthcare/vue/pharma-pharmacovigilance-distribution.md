# Liberu Health Laravel Inertia 3 + Vue 3: Pharmacovigilance, Recalls & GDP Distribution

- **Host repository:** [`project-healthcare-laravel-inertia-vue`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-vue)
- **Authoritative specs:** [Feature](../features/pharma-pharmacovigilance-distribution.md) · [Core](../core/pharma-pharmacovigilance-distribution.md) · [API](../api/pharma-pharmacovigilance-distribution.md)

## Inertia 3 + Vue 3 Specification
- **SFCs & Composables:** `<script setup lang="ts">` pages and typed composables consuming server-allowlisted props for `safety_signals, pv_cases, recall_notices, serialised_units, distribution_shipments, cold_chain_excursions`.
- **Forms & Concurrency:** Inertia `useForm` with `Idempotency-Key`, `422` field error binding, and `409`/`412` conflict resolution prompts.
- **Accessibility & PHI Guard:** Loading/empty/`403` states, WCAG 2.2 AA focus management, and zero PHI in URLs, analytics, or `localStorage`.
- **Safety:** Rapid batch recall propagation to pharmacy/hospital stock; tamper-evident excursion logging.
