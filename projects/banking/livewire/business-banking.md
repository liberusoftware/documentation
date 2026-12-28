# Liberu Banking Livewire 4: Business Banking, Expenses & Treasury

- **Host repository:** [`project-banking-laravel-php-filament`](https://github.com/liberusoftware/project-banking-laravel-php-filament)
- **Specs:** [Feature](../features/business-banking.md) · [Core](../core/business-banking.md) · [API](../api/business-banking.md)

## Livewire 4 Component Contract
- **State & Locking:** Server-authoritative state with `#[Locked]` on IDs/tenant keys and `#[Computed]` for derived read projections; zero sensitive PII/PAN in public snapshot properties.
- **Actions & Validation:** Livewire Form Objects delegating directly to `module-banking-business-banking` core actions; every public action calls `$this->authorize(...)`.
- **Real-Time & UX:** Laravel Reverb listeners for live status updates (`approval: pending -> approved | rejected; payout_batch: uploaded -> validated -> executing -> completed`), `wire:loading` skeletons, `wire:confirm` on destructive/financial actions, and WCAG 2.2 AA markup.
