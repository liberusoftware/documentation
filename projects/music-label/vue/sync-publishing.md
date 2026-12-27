# Liberu Music Label Laravel + Inertia 3 + Vue 3: Sync Licensing & PRO/CMO Publishing

- **Host repository:** [`project-music-label-laravel-inertia-vue`](https://github.com/liberusoftware/project-music-label-laravel-inertia-vue)
- **Specs:** [Feature](../features/sync-publishing.md) · [Core](../core/sync-publishing.md) · [API](../api/sync-publishing.md)

## Presentation & Boundary Contract
- **Scope:** Sync briefs, track pitching, cue sheets, sync quotes/licenses, and PRO/CMO registrations (PRS, PPL, MCPS, ASCAP, BMI).
- **Contract:** Consumes `/api/v1/label/sync` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
