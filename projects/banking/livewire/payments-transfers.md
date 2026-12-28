# Liberu Banking Livewire 4: Domestic, SEPA, SWIFT & P2P Payments

- **Host repository:** [`project-banking-laravel-php-filament`](https://github.com/liberusoftware/project-banking-laravel-php-filament)
- **Specs:** [Feature](../features/payments-transfers.md) · [Core](../core/payments-transfers.md) · [API](../api/payments-transfers.md)

## Livewire 4 Component Contract
- **State & Locking:** Server-authoritative state with `#[Locked]` on IDs/tenant keys and `#[Computed]` for derived read projections; zero sensitive PII/PAN in public snapshot properties.
- **Actions & Validation:** Livewire Form Objects delegating directly to `module-banking-payments-transfers` core actions; every public action calls `$this->authorize(...)`.
- **Real-Time & UX:** Laravel Reverb listeners for live status updates (`pending -> compliance_hold -> authorized -> dispatched -> settled | reversed | failed`), `wire:loading` skeletons, `wire:confirm` on destructive/financial actions, and WCAG 2.2 AA markup.
