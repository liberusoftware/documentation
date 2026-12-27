# Liberu Music Label Flutter & Dart Mobile/Desktop: A&R Demos & Talent Scouting

- **Host repository:** [`project-music-label-mobile-flutter`](https://github.com/liberusoftware/project-music-label-mobile-flutter)
- **Specs:** [Feature](../features/ar-demos.md) · [Core](../core/ar-demos.md) · [API](../api/ar-demos.md)

## Presentation & Boundary Contract
- **Scope:** Demo submission intake, A&R listening queues, scoring, feedback, clearance checks, and signing approval workflows.
- **Contract:** Consumes `/api/v1/label/ar` or server-allowlisted Inertia/Filament/Livewire props; never duplicates royalty math, split validation, or authorization on the client.
