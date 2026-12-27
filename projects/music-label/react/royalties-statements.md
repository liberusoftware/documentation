# Liberu Music Label Laravel + Inertia 3 + React 19.2: Royalties, Recoupment & Statements

- **Host repository:** [`project-music-label-laravel-inertia-react`](https://github.com/liberusoftware/project-music-label-laravel-inertia-react)
- **Specs:** [Feature](../features/royalties-statements.md) · [Core](../core/royalties-statements.md) · [API](../api/royalties-statements.md)

## Presentation & Boundary Contract
- **Scope:** DSP sales/streaming DSR ingestion, advance recoupment, split calculations, artist royalty statements, and payout approvals.
- **Contract:** Consumes `/api/v1/label/royalties` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
