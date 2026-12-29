# Liberu Health — user guide

Liberu Health documents a configurable healthcare platform for provider organizations, clinicians, patients, pharmacies, laboratories and hospital operations. Capabilities are subject to local configuration, professional role, clinical governance, interoperability agreements and safety approval. This guide is operational orientation, not clinical advice or a substitute for local policy.

## Getting started

1. Sign in through your organization's approved identity provider and complete required MFA.
2. Confirm the correct organization, site and care context before opening a patient record.
3. Access only records required for your assigned role and current task.
4. Review consent, confidentiality and disclosure indicators before sharing information.
5. Record clinical changes with the required author, time, provenance and reason; follow local signing and amendment procedures.

## Common workflows

- **Patient identity:** search using approved identifiers and resolve potential duplicates through the governed matching workflow; do not create a second record to bypass a match warning.
- **Appointments and encounters:** use the scheduling and encounter workflows configured for your service; record attendance, notes, diagnoses, referrals and follow-up in the appropriate context.
- **Medication and results:** follow local prescribing, reconciliation, dispensing and critical-result escalation procedures.
- **Documents and interoperability:** verify recipient, purpose, patient context and disclosure basis before exporting or exchanging information.
- **Patient portal:** patients and authorized proxies should review identity, consent and proxy permissions before accessing shared information.

## Clinical safety and privacy

Use break-glass access only under the organization's emergency policy and provide the required reason. Never share credentials or export patient data to personal storage. Report suspected misidentification, unsafe workflow behavior, privacy incidents or data-integrity issues through the designated clinical safety and information-governance routes. Do not treat an unverified integration status as proof that a message or result was received.

## Module guide index

See [healthcare module guides](modules/README.md) for the capability map and related developer specifications. See the [developer project scope](../../../projects/healthcare/HEALTHCARE.md) for architecture, safety controls and integration contracts.
