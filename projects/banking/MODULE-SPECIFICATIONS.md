# Liberu Banking — Independent Module Technical Specifications

**Status:** target design; package identifiers require manifest verification. Banking is a technology platform, not a licensed bank, EMI, MSB, VASP or broker. Production operators must obtain the applicable licences and regulated partners.

## Architecture contract

Use a modular monolith with independently versioned packages. Each module owns its tables, migrations, invariants, policies, actions, queries and outbox events. PostgreSQL is authoritative; Redis is cache/coordination only; object storage holds evidence. Resolve customer, business, tenant, legal entity and account scope server-side. Money uses integer minor/atomic units with explicit ISO-4217 or asset code and scale; never binary floating point. External mutations require idempotency. Posted ledger entries are immutable; corrections use compensating entries.

Provider adapters (KYC, sanctions, payment rails, issuer, custody, broker and FX) expose versioned contracts. Provider credentials are secrets. A timeout after dispatch is an uncertain outcome requiring reconciliation, not blind resubmission.

## Module contracts

### 1. customer-kyc-onboarding — Customer identity, KYC/KYB and onboarding
Owns customer/business profiles, beneficial owners, identity claims, verification cases, evidence references, risk classification and onboarding state. Keep legal identity separate from login principal. Evidence records source, jurisdiction, timestamp, expiry and reviewer. Commands: submit, attach evidence, screen, request remediation, approve, reject, suspend. Events: CustomerOnboardingSubmitted, VerificationCompleted, CustomerRiskChanged. Depends on platform identity, files-media, audit and provider adapters. Test duplicate identity, expired evidence, spoofed/replayed callbacks, reviewer separation and tenant concealment.

### 2. multi-currency-accounts — Accounts, IBANs and vaults
Owns account agreements, holders, identifiers, currency/asset denomination, status, limits and vault relationships. Each account has one ledger denomination; holder/mandate changes are effective-dated; closed accounts reject new debits; available balance derives from postings and active holds. Commands: open, freeze, close, assign holder, change limits, create vault. Events: AccountOpened, AccountRestricted, AccountClosed. Depends on customer and ledger. Test ownership, mandate, status transitions, projection reconciliation and concurrency.

### 3. double-entry-ledger — Ledger and balances
Owns ledger accounts, journals, immutable entries, holds, balance projections and reconciliation references. Debits equal credits per asset; entries cannot be updated/deleted; integer atomic units only; idempotency key required; holds cannot exceed policy-available funds; corrections are compensating journals. Commands: post journal, place/capture/release hold, reverse, reconcile. Events: LedgerJournalPosted, BalanceHoldPlaced, HoldCaptured, ReconciliationVarianceDetected. Consumed by payments, cards, FX, credit and treasury. Test property-based balance invariants, concurrent holds, duplicate posting, reversal, precision and full rebuild.

### 4. fx-currency-exchange — FX pricing and execution
Owns rate observations, quotes, spread/fee policy, orders, executions and settlement allocation. Quote pins source, timestamp, pair, side, precision and expiry; accepted quote is immutable; customer price and provider execution are separately recorded. Commands: quote, accept, execute, expire, cancel, settle. Events: FxQuoteIssued, FxOrderExecuted, FxSettlementFailed. Depends on accounts, ledger and provider adapters. Test stale quotes, partial settlement, provider mismatch and replay.

### 5. payments-transfers — Payment orchestration
Owns payment intent, beneficiary, rail routing, payment state, fees, dispatch and reconciliation references. Compliance/limits run before dispatch; ledger hold is placed before rail call; accepted, pending, settled, returned and reversed are distinct; ISO 20022/provider references retained; uncertain timeouts reconciled before retry. Commands: create, authorize, screen, dispatch, acknowledge, settle, return, cancel. Events: PaymentInitiated, PaymentDispatched, PaymentSettled, PaymentReturned. Depends on accounts, ledger, fraud/AML and rail adapters. Test duplicate request, accepted timeout, returns, partial settlement and sanctions hold.

### 6. cards-issuing — Card lifecycle and authorization
Owns token references, physical/virtual card lifecycle, controls, authorization, clearing and dispute references. Never store raw PAN/CVV without separately approved PCI design; use issuer tokenization. Authorization, clearing and reversal are separate. Commands: issue, activate, freeze, replace, change controls, authorize, clear. Events: CardIssued, CardFrozen, CardAuthorizationReceived, CardClearingPosted. Depends on accounts, ledger, risk and issuer adapter. Test duplicate auth, partial clearing, reversal, lost card and issuer outage.

### 7. crypto-exchange — Digital asset wallet and exchange
Owns asset registry, wallet references, deposit/withdrawal intents, custody reconciliation and staking position references. Network/asset pair explicit; confirmation and reorg policy chain-specific; private keys remain with approved custodian/HSM; sanctions screening precedes withdrawals. Commands: allocate address, observe/confirm deposit, request/screen/approve/dispatch withdrawal, reconcile. Events: DepositConfirmed, WithdrawalApproved, CustodyVarianceDetected. Depends on customer, ledger, fraud/AML and custody adapter. Test reorg, duplicate chain events, wrong network and withdrawal replay.

### 8. shares-trading — Securities and commodity orders
Owns instrument reference, suitability evidence references, orders, executions, positions and corporate-action references. Distinguish fractional beneficial interest from whole-security custody; retain price/time/source/venue; broker/custodian remains authoritative for custody. Commands: place, amend, cancel, route, execute, allocate, reconcile. Events: OrderAccepted, TradeExecuted, PositionReconciled. Depends on customer, cash ledger, risk and broker adapter. Test partial fills, cancel race, market halt and corporate action.

### 9. business-banking — Business accounts, treasury and expenses
Owns business mandates, delegated authority, approval chains, expense claims, corporate card allocations, bulk-payment batches and treasury projections. Maker/checker separation; effective-dated thresholds/quorum; prohibited self-approval; batch totals reconcile to child transfers. Commands: configure mandate, submit expense, approve batch, release payment. Events: BusinessMandateChanged, PaymentBatchApproved. Depends on organisations, accounts, payments, cards and ledger. Test segregation, revoked approver and partial batch failure.

### 10. lending-credit — Credit, overdrafts and BNPL
Owns applications, affordability evidence, decisions, facilities, drawdowns, schedules and arrears. Retain rationale and policy/model version; affordability and disclosures are jurisdiction-specific; calculation deterministic. Commands: apply, assess, approve, decline, draw, reschedule, collect, close. Events: CreditDecisionRecorded, FacilityDrawn, RepaymentMissed. Depends on customer, ledger, payments and risk. Test schedule accuracy, policy replay, hardship and arrears.

### 11. subscriptions-perks — Plans, fees, rewards and entitlements
Owns banking product plans, fee schedules, eligibility, entitlements and reward accrual/redemption. Version plan terms; expose fee basis; reward is not money until converted/posted; generic invoices and subscriptions belong to Billing. Commands: subscribe, change plan, calculate fee, accrue/redeem reward. Events: PlanChanged, EntitlementGranted, RewardAccrued. Depends on customer and Billing/ledger contracts. Test mid-cycle change, expiry and duplicate reward.

### 12. budgeting-analytics — Personal finance insights
Owns user categorisation rules, budgets, goals and derived projections. Analytics never overwrites ledger facts; source permissions apply; explain categorisation confidence and user overrides. Commands: categorise, set budget, create goal, refresh projection. Event: BudgetThresholdReached. Depends on read-only ledger contract and notifications. Test projection rebuild and permission filtering.

### 13. open-banking-api — Open Banking and TPP access
Owns TPP references, consent grants, scopes, access sessions, disclosure and delegated payment requests. SCA, expiry and revocation are enforced; least-privilege scopes; never trust client-supplied account ownership. Commands: authorize, revoke, refresh, disclose, initiate delegated payment. Events: OpenBankingConsentGranted, ConsentRevoked, AccountDataDisclosed. Depends on identity, accounts, payments and audit. Test revoked consent, scope escalation and token replay.

### 14. fraud-aml-compliance — Fraud, sanctions and financial crime
Owns screening cases, risk signals, alert triage, investigations, restrictions and decision history. Separate signal from adjudicated decision; retain source/version and analyst rationale; protect case access; provider callbacks authenticated; thresholds are jurisdiction-specific. Commands: screen, score, alert, assign, investigate, restrict, release. Events: RiskAlertRaised, AccountRestrictionApplied. Depends on identity, payments, accounts, crypto, cards and audit. Test false-positive review, replay and restricted transaction.

### 15. platform-tenancy-audit — Banking-specific governance
Owns banking tenant/brand/legal-entity mapping, jurisdiction configuration, provider bindings, product enablement and evidence export; it does not replace platform tenancy or audit. Fail closed on missing context; never infer a licence from configuration. Commands: configure jurisdiction, bind provider, enable product, export evidence. Events: BankingEntityConfigured, ProviderBindingChanged. Depends on platform tenancy, identity, audit and module manager. Test tenant escape, provider separation and disabled capability.

## Mandatory contracts and release gates

- LedgerPostingContract: balanced immutable journal and hold lifecycle.
- PaymentExecutionContract: idempotent intent, dispatch, acknowledgement and reconciliation.
- AccountingJournalContract: bridge to Accounting ERP GL; banking ledger is not enterprise GL.
- BillingInvoiceContract: generic invoice/subscription collection; Banking owns banking-specific fee entitlement only.

Production gate: operator licensing/partner model, threat model, PCI scope where applicable, AML/sanctions obligations, SCA, reconciliation, incident response, disaster recovery, penetration testing and independent security review. Rust, Go and Dart adapters must pass the same domain contract suite; generated plans are not implementation evidence.
