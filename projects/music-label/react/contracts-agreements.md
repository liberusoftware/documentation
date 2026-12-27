# Liberu Music Label Laravel + Inertia 3 + React 19.2: Recording & Distribution Agreements

- **Host repository:** [`project-music-label-laravel-inertia-react`](https://github.com/liberusoftware/project-music-label-laravel-inertia-react)
- **Specs:** [Feature](../features/contracts-agreements.md) · [Core](../core/contracts-agreements.md) · [API](../api/contracts-agreements.md)

## Presentation & Boundary Contract
- **Scope:** Recording contracts, 360 deals, distribution-only deals, advance/recoupment terms, option periods, and e-signature tracking.
- **Contract:** Consumes `/api/v1/label/contracts` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
