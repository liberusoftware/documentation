# Liberu Music Label Laravel + Inertia 3 + React 19.2: Rights, Splits & Clearances

- **Host repository:** [`project-music-label-laravel-inertia-react`](https://github.com/liberusoftware/project-music-label-laravel-inertia-react)
- **Specs:** [Feature](../features/rights-licensing.md) · [Core](../core/rights-licensing.md) · [API](../api/rights-licensing.md)

## Presentation & Boundary Contract
- **Scope:** Master & publishing ownership splits, territory/term restrictions, sample clearances, and rights-conflict detection.
- **Contract:** Consumes `/api/v1/label/rights` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
