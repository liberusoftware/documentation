# Liberu Health Laravel Inertia 3 + Vue 3: Patient Registry & Identity Matching

- **Host repository:** [`project-healthcare-laravel-inertia-vue`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-vue)
- **Authoritative specs:** [Feature](../features/patient-registry.md) · [Core](../core/patient-registry.md) · [API](../api/patient-registry.md)

## Inertia 3 + Vue 3 Specification
- **SFCs & Composables:** `<script setup lang="ts">` pages and typed composables consuming server-allowlisted props for `patients, patient_identifiers, patient_names, patient_addresses, representatives, identity_matches`.
- **Forms & Concurrency:** Inertia `useForm` with `Idempotency-Key`, `422` field error binding, and `409`/`412` conflict resolution prompts.
- **Accessibility & PHI Guard:** Loading/empty/`403` states, WCAG 2.2 AA focus management, and zero PHI in URLs, analytics, or `localStorage`.
- **Safety:** No unsafe automatic merge; persistent patient identity banner; dual-identifier verification before high-risk clinical actions.
