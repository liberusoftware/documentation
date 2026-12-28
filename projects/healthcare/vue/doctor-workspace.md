# Liberu Health Laravel Inertia 3 + Vue 3: Liberu Doctor Clinician Workspace

- **Host repository:** [`project-healthcare-laravel-inertia-vue`](https://github.com/liberusoftware/project-healthcare-laravel-inertia-vue)
- **Authoritative specs:** [Feature](../features/doctor-workspace.md) · [Core](../core/doctor-workspace.md) · [API](../api/doctor-workspace.md)

## Inertia 3 + Vue 3 Specification
- **SFCs & Composables:** `<script setup lang="ts">` pages and typed composables consuming server-allowlisted props for `clinician_worklists, task_queues, result_acknowledgements, clinical_inbox_items`.
- **Forms & Concurrency:** Inertia `useForm` with `Idempotency-Key`, `422` field error binding, and `409`/`412` conflict resolution prompts.
- **Accessibility & PHI Guard:** Loading/empty/`403` states, WCAG 2.2 AA focus management, and zero PHI in URLs, analytics, or `localStorage`.
- **Safety:** Persistent active-patient context guard; track acknowledgement of abnormal/critical results.
