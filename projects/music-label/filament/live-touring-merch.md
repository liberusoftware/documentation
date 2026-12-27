# Liberu Music Label Laravel + Filament 5: Touring, Settlements & Merchandising

- **Host repository:** [`project-music-label-laravel-php-filament`](https://github.com/liberusoftware/project-music-label-laravel-php-filament)
- **Specs:** [Feature](../features/live-touring-merch.md) · [Core](../core/live-touring-merch.md) · [API](../api/live-touring-merch.md)

## Presentation & Boundary Contract
- **Scope:** Tour routing, venue settlements, festival appearances, physical vinyl/CD pressing runs, and D2C merch coordination.
- **Contract:** Consumes `/api/v1/label/live-merch` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
