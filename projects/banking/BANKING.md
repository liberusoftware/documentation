# Liberu Banking — Product & Functional Scope

## Purpose
Deliver a complete Revolut- and Wise-inspired digital banking and wealth technology platform covering personal banking, business banking, multi-currency accounts & IBANs, real-time FX, domestic/SEPA/SWIFT/P2P payments, physical/virtual/disposable cards, custodial crypto exchange & staking, fractional shares/ETFs/commodities trading, personal credit/BNPL, membership perks, spend analytics, and PSD2 Open Banking APIs across **web, mobile, and desktop** hosts.

## Production Licensing Disclaimer
Liberu Banking provides the **software technology stack and provider adapter interfaces** (KYC/KYB, card issuing, payment rails, crypto custody, brokerage execution, AML/sanctions screening). Liberu Software is not a licensed bank, EMI, MSB, VASP, or broker-dealer; production operators must register and contract with licensed partners/regulators in their operating jurisdictions.

## Actors
- **Personal Customers:** Multi-currency wallets, cards, P2P, FX, vaults, crypto, shares, credit, budgeting.
- **Business Customers & Finance Teams:** Multi-user business accounts, dual-approval workflows, corporate cards, bulk payouts, expense management, treasury.
- **Compliance, Risk & Operations Staff:** KYC/KYB reviewers, AML/fraud analysts, treasury & reconciliation operators (Filament 5 / Desktop workstation).
- **External Partners & TPPs:** Open Banking AIS/PIS third-party providers, card processors, payment rail gateways, crypto custodians, executing brokers.

## Technical specification authority

The authoritative module-by-module design is maintained in [Independent Module Technical Specifications](MODULE-SPECIFICATIONS.md), alongside this product scope and the [cross-project module ownership and duplication analysis](../../architecture/CROSS-PROJECT-MODULE-REUSE.md). Use those documents when implementing package boundaries, data ownership, public contracts, invariants, dependencies and acceptance tests. A specification is not proof that a package is implemented or released.
