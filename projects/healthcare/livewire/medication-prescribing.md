# Liberu Health Livewire 4: Medication Catalogue & Prescribing

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/medication-prescribing.md) · [Core](../core/medication-prescribing.md) · [API](../api/medication-prescribing.md)

## Livewire 4 Component Contract
- **State & Security:** Use `#[Locked]` on record/tenant IDs and `#[Computed]` for derived projections; never store unmasked PHI in public Livewire snapshot payloads.
- **Actions & Validation:** Livewire Form Objects delegate 100% of business rules to `module-healthcare-medication-prescribing`; every public method calls `$this->authorize(...)`.
- **UX & Accessibility:** `wire:loading` skeletons, `wire:confirm` on high-risk clinical actions, WCAG 2.2 AA compliance, and `Separate request, authorisation, dispense, administration, and patient-reported statement; preserve dose, units, route; require override reason for alerts.`
