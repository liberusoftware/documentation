# Liberu Health Livewire 4: Scheduling & Appointments

- **Host repository:** [`project-healthcare-laravel-php-filament`](https://github.com/liberusoftware/project-healthcare-laravel-php-filament)
- **Authoritative specs:** [Feature](../features/scheduling-appointments.md) · [Core](../core/scheduling-appointments.md) · [API](../api/scheduling-appointments.md)

## Livewire 4 Component Contract
- **State & Security:** Use `#[Locked]` on record/tenant IDs and `#[Computed]` for derived projections; never store unmasked PHI in public Livewire snapshot payloads.
- **Actions & Validation:** Livewire Form Objects delegate 100% of business rules to `module-healthcare-scheduling-appointments`; every public method calls `$this->authorize(...)`.
- **UX & Accessibility:** `wire:loading` skeletons, `wire:confirm` on high-risk clinical actions, WCAG 2.2 AA compliance, and `Prevent double-booking via optimistic concurrency; confirm patient identity on check-in and arrival.`
