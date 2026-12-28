# Liberu Health Livewire 4: Patient Registry & Identity Matching

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/patient-registry.md) · [Core](../core/patient-registry.md) · [API](../api/patient-registry.md)

## Livewire 4 Component Contract
- **State & Security:** Use `#[Locked]` on record/tenant IDs and `#[Computed]` for derived projections; never store unmasked PHI in public Livewire snapshot payloads.
- **Actions & Validation:** Livewire Form Objects delegate 100% of business rules to `module-healthcare-patient-registry`; every public method calls `$this->authorize(...)`.
- **UX & Accessibility:** `wire:loading` skeletons, `wire:confirm` on high-risk clinical actions, WCAG 2.2 AA compliance, and `No unsafe automatic merge; persistent patient identity banner; dual-identifier verification before high-risk clinical actions.`
