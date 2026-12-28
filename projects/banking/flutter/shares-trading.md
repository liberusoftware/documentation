# Liberu Banking Flutter & Dart Mobile/Desktop: Fractional Shares, ETFs & Commodities

- **Host repository:** [`project-banking-mobile-flutter`](https://github.com/liberusoftware/project-banking-mobile-flutter)
- **Specs:** [Feature](../features/shares-trading.md) · [Core](../core/shares-trading.md) · [API](../api/shares-trading.md)

## Presentation & Boundary Contract
- **Scope:** Brokerage cash & custody sub-accounts, fractional & whole-share market/limit orders, ETFs & commodities (gold/silver), dividends/corporate actions, and portfolio P&L.
- **Contract:** Consumes `/api/v1/banking/trading` or server-allowlisted props; never duplicates ledger math, FX pricing, risk scoring, or authorization on the client.
