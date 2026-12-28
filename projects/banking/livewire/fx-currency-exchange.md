# Liberu Banking Livewire 4: Real-Time FX & Multi-Currency Exchange

- **Host repository:** [`project-banking-laravel-php-filament`](https://github.com/liberusoftware/project-banking-laravel-php-filament)
- **Specs:** [Feature](../features/fx-currency-exchange.md) · [Core](../core/fx-currency-exchange.md) · [API](../api/fx-currency-exchange.md)

## Livewire 4 Component Contract
- **State & Locking:** Server-authoritative state with `#[Locked]` on IDs/tenant keys and `#[Computed]` for derived read projections; zero sensitive PII/PAN in public snapshot properties.
- **Actions & Validation:** Livewire Form Objects delegating directly to `module-banking-fx-currency-exchange` core actions; every public action calls `$this->authorize(...)`.
- **Real-Time & UX:** Laravel Reverb listeners for live status updates (`quote: open -> executed | expired; limit_order: active -> filled | cancelled`), `wire:loading` skeletons, `wire:confirm` on destructive/financial actions, and WCAG 2.2 AA markup.
