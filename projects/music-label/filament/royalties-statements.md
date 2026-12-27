# Liberu Music Label Laravel + Filament 5: Royalties, Recoupment & Statements

- **Host repository:** [`project-music-label-laravel-php-filament`](https://github.com/liberusoftware/project-music-label-laravel-php-filament)
- **Specs:** [Feature](../features/royalties-statements.md) · [Core](../core/royalties-statements.md) · [API](../api/royalties-statements.md)

## Presentation & Boundary Contract
- **Scope:** DSP sales/streaming DSR ingestion, advance recoupment, split calculations, artist royalty statements, and payout approvals.
- **Contract:** Consumes `/api/v1/label/royalties` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
