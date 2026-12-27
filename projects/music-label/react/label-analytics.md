# Liberu Music Label Laravel + Inertia 3 + React 19.2: Label & DSP Performance Analytics

- **Host repository:** [`project-music-label-laravel-inertia-react`](https://github.com/liberusoftware/project-music-label-laravel-inertia-react)
- **Specs:** [Feature](../features/label-analytics.md) · [Core](../core/label-analytics.md) · [API](../api/label-analytics.md)

## Presentation & Boundary Contract
- **Scope:** Cross-DSP streaming telemetry, territory heatmaps, playlist placement tracking, and release ROI attribution.
- **Contract:** Consumes `/api/v1/label/analytics` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
