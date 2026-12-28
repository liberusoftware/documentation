# Liberu Health Livewire 4: Encounters, Notes, Diagnoses & Referrals

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/clinical-encounters.md) · [Core](../core/clinical-encounters.md) · [API](../api/clinical-encounters.md)

## Livewire 4 Component Contract
- **State & Security:** Use `#[Locked]` on record/tenant IDs and `#[Computed]` for derived projections; never store unmasked PHI in public Livewire snapshot payloads.
- **Actions & Validation:** Livewire Form Objects delegate 100% of business rules to `module-healthcare-clinical-encounters`; every public method calls `$this->authorize(...)`.
- **UX & Accessibility:** `wire:loading` skeletons, `wire:confirm` on high-risk clinical actions, WCAG 2.2 AA compliance, and `Verify patient and encounter context before signing; track referral destination, transmission ACK, and receipt.`
