# Screen implementation report

## Scope
PrimaryScreens exports the default component with screen, go, notify props for SCR-03 Overview, SCR-04 Today, SCR-09 Reference Rate Pending, SCR-10 Delivery Dashboard, SCR-16 Received & Due. TradeForms exports named LedgerScreens for SCR-07 and SCR-08. FulfilmentScreens default covers SCR-11–15 and SCR-17–20. SupportScreens named export covers SCR-01–02 and SCR-21–23. App and shared UI/styles remain root-owned.

Primary views use compact parchment summaries, sage party groups, gold segments and Phosphor icons. Phone/tablet primary tables become vertically nested, labelled booking cards at <=1023px. Policy explanations in supporting forms use collapsed Operational details; error/success feedback remains visible. Payment entries and manual balances stay independent. Cancellation preserves original/confirmed quantities; same-company/metal partial editable offsets retain both prices.

## Checks
Read selected Emerald image and binding reference contract, latest decisions and emerald-reference/AGENTS.md. Applied UI/UX Pro Max responsive-table guidance from CLI query. Production build passed on 7 November 2026 (Vite plus Sites preparation). Browser validation is assigned to the root agent to avoid shared-browser contention.

## Limits
Supporting sixteen views are design-system extensions; no accepted high-fidelity source exists for their literal layouts. All form actions are session mock interactions, with no live transactions, real credential creation, external sends or durable backend. Separate screen demonstration state is not authoritative shared storage. Final browser/build verification after concurrent integration remains with root.
