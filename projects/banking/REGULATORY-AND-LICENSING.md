# Liberu Banking — Regulatory & Licensing Boundary

## Technology Provider vs. Regulated Entity
Liberu Banking is delivered purely as **application software and modular domain architecture**.
- **Not a Bank / EMI / MSB / VASP / Broker:** Deploying this codebase does not confer any financial, banking, payment, crypto, or securities license.
- **Operator Responsibility:** End-user organizations deploying Liberu Banking in production must obtain appropriate registrations/licenses (e.g., FCA EMI/Bank, FinCEN MSB/State MTL, MiCA CASP, SEC/FINRA broker-dealer, or equivalent) or operate under a licensed Banking-as-a-Service (BaaS) sponsor.
- **Adapter-Driven Compliance:** All regulated touchpoints (KYC/KYB, sanctions/PEP, payment rails, card issuing, crypto custody, securities execution, SAR/STR reporting) are isolated behind explicit provider contracts so operators can plug in their licensed partners.
