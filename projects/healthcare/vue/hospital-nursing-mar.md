# Liberu Health Laravel Inertia 3 + Vue 3: Nursing Observations & eMAR

- **Host repository:** [`project-healthcare-laravel-inertia-vue`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-vue)
- **Authoritative specs:** [Feature](../features/hospital-nursing-mar.md) · [Core](../core/hospital-nursing-mar.md) · [API](../api/hospital-nursing-mar.md)

## Inertia 3 + Vue 3 Specification
- **SFCs & Composables:** `<script setup lang="ts">` pages and typed composables consuming server-allowlisted props for `nursing_observations, early_warning_scores, medication_administrations, mar_schedules`.
- **Forms & Concurrency:** Inertia `useForm` with `Idempotency-Key`, `422` field error binding, and `409`/`412` conflict resolution prompts.
- **Accessibility & PHI Guard:** Loading/empty/`403` states, WCAG 2.2 AA focus management, and zero PHI in URLs, analytics, or `localStorage`.
- **Safety:** Closed-loop patient + medication barcode/dual-ID verification; explicit witness/co-signature for high-risk administrations.
