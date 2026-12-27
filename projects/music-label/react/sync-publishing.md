# Liberu Music Label Laravel + Inertia 3 + React 19.2: Sync Licensing & PRO/CMO Publishing

- **Host repository:** [`project-music-label-laravel-inertia-react`](https://github.com/liberusoftware/project-music-label-laravel-inertia-react)
- **Specs:** [Feature](../features/sync-publishing.md) · [Core](../core/sync-publishing.md) · [API](../api/sync-publishing.md)

## Presentation & Boundary Contract
- **Scope:** Sync briefs, track pitching, cue sheets, sync quotes/licenses, and PRO/CMO registrations (PRS, PPL, MCPS, ASCAP, BMI).
- **Contract:** Consumes `/api/v1/label/sync` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
