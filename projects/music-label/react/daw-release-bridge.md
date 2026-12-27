# Liberu Music Label Laravel + Inertia 3 + React 19.2: DAW Master Handoff Bridge (Read-Only Contract)

- **Host repository:** [`project-music-label-laravel-inertia-react`](https://github.com/liberusoftware/project-music-label-laravel-inertia-react)
- **Specs:** [Feature](../features/daw-release-bridge.md) · [Core](../core/daw-release-bridge.md) · [API](../api/daw-release-bridge.md)

## Presentation & Boundary Contract
- **Scope:** Optional decoupled bridge importing approved master audio, stems, BPM/key, and ISRC metadata from Liberu Music DAW without modifying DAW internals.
- **Contract:** Consumes `/api/v1/label/daw-bridge` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
