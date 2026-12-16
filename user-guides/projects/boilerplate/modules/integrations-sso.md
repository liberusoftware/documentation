# Integrations SSO — end-user guide

**Project:** [Liberu Laravel Boilerplate](../README.md)
**Core module:** [integrations-sso.md](../../../../projects/boilerplate/core/integrations-sso.md)
**Shared experience standard:** [Web and mobile](../../../WEB-AND-MOBILE.md)

<!-- module-scope:start -->
**Availability:** this is a task/experience contract. Confirm the enabled application and your permitted actions; a documented capability or source package does not prove that every screen is deployed.

## Module-specific scope

The intended **Integrations SSO** workspace covers: OIDC and SAML 2.0 SSO connections, metadata, ACS/SLO controllers, JIT user provisioning, enforcement middleware, SSRF guards, and Filament resources extending liberusoftware/integrations.

The relevant capability areas are **SSO Integrations**. Use their actual enabled screens/operations rather than treating every area as an interchangeable create/edit/delete resource.

## Follow the task safely

1. Open the enabled module from the appropriate project workspace and confirm the current account/team and any relevant entity, store, site or record scope.
2. Review the selected record/context, current state, source evidence and available actions. A visible action can still be restricted by record policy, approval, version or effective date.
3. Enter the required information using the actual form labels and authorized choices. Review any preview/approval summary and submit the explicit action; a generic status edit is not a substitute for a business transition.
4. Read the result. Queued/running means work continues; confirm a final business outcome only when the owner reports it. Keep an operation/reference link for long-running or uncertain work.
5. Correct field errors with the safe draft preserved. Reload/review a changed record before resubmitting; after a timeout, inspect the existing operation/current record before repeating a write.

## Administrator and developer references

The [source map](../../../../projects/boilerplate/SOURCE-MAPPING.md#integrations-sso) distinguishes target requirements, source identities and layer availability. It does not certify runtime parity.

Extracted package reference: [`liberusoftware/integrations-sso`](../../../../modules/source/liberusoftware--integrations-sso.md).

Presentation/transport detail: [API plan](../../../../projects/boilerplate/api/integrations-sso.md) · [Next.js plan and shared adapter home](../../../../projects/boilerplate/nextjs/integrations-sso.md). Inertia and independent API clients can share domain/UI contracts while keeping their navigation, session and form lifecycles separate.
<!-- module-scope:end -->

## What users see

See context, one primary action, result/status, and a clear recovery path. The module should explain its purpose in the page heading, keep related evidence close to the decision, and never require users to understand internal package names.

## Visible states

- **Empty:** explain what is missing and the next useful setup or discovery step.
- **Success:** confirm what changed, when, and what the user can do next.
- **Queued:** show that processing continues, who owns it, and where progress appears.
- **Failure/conflict:** explain the problem in plain language and provide retry, review, or support recovery.
- **Denied:** explain the safe reason and an appropriate request/access path.
