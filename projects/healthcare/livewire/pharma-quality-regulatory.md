# Liberu Health Livewire 4: Pharma QMS, Deviations, CAPA & Submissions

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/pharma-quality-regulatory.md) · [Core](../core/pharma-quality-regulatory.md) · [API](../api/pharma-quality-regulatory.md)

## Livewire 4 Component Contract
- **State & Security:** Use `#[Locked]` on record/tenant IDs and `#[Computed]` for derived projections; never store unmasked PHI in public Livewire snapshot payloads.
- **Actions & Validation:** Livewire Form Objects delegate 100% of business rules to `module-healthcare-pharma-quality-regulatory`; every public method calls `$this->authorize(...)`.
- **UX & Accessibility:** `wire:loading` skeletons, `wire:confirm` on high-risk clinical actions, WCAG 2.2 AA compliance, and `GMP/validated-system audit trails (21 CFR Part 11 / Annex 11 principles); electronic signatures for QP batch release.`
