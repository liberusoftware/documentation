# Liberu Music Label Flutter & Dart Mobile/Desktop: Label & DSP Performance Analytics

- **Host repository:** [`project-music-label-mobile-flutter`](https://github.com/liberusoftware/project-music-label-mobile-flutter)
- **Specs:** [Feature](../features/label-analytics.md) · [Core](../core/label-analytics.md) · [API](../api/label-analytics.md)

## Presentation & Boundary Contract
- **Scope:** Cross-DSP streaming telemetry, territory heatmaps, playlist placement tracking, and release ROI attribution.
- **Contract:** Consumes `/api/v1/label/analytics` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
