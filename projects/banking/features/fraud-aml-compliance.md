# Liberu Banking Feature: Fraud Detection, AML & Regulatory Hooks

- **Category:** Risk & Compliance
- **Domain ownership:** Real-time transaction velocity & anomaly scoring, AML/CTF rule engine, sanctions/PEP alert triage, SAR/STR case management, and configurable jurisdiction compliance adapters.
- **Canonical entities:** `risk_rules, fraud_alerts, aml_cases, compliance_holds, sar_reports, audit_decisions`
- **API boundary:** `/api/v1/banking/compliance`
- **Contracts & invariants:** Evaluates synchronous pre-flight checks for `payments-transfers`, `cards-issuing`, `crypto-exchange`, and `shares-trading`. Fail-closed on high-risk holds; immutable case decision trail; technology-only provider hooks (production operators supply licensed compliance registrations).

## Layer Specifications
- [Core](../core/fraud-aml-compliance.md) · [API](../api/fraud-aml-compliance.md) · [Filament](../filament/fraud-aml-compliance.md) · [Livewire](../livewire/fraud-aml-compliance.md) · [Inertia React](../react/fraud-aml-compliance.md) · [Inertia Vue](../vue/fraud-aml-compliance.md) · [Laravel Rust](../laravel-rust/fraud-aml-compliance.md) · [Laravel Go](../laravel-go/fraud-aml-compliance.md) · [Next.js](../nextjs/fraud-aml-compliance.md) · [Nuxt](../nuxt/fraud-aml-compliance.md) · [React Native](../react-native/fraud-aml-compliance.md) · [Flutter & Dart](../flutter/fraud-aml-compliance.md)
