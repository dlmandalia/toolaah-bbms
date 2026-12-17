# Bullion Booking and Delivery complete developer handoff

Version1.4 | 7 November2026 | Final Q&A baseline Q1–Q60

Give this entire folder or its ZIP to the developer/developing agent. Start with [the execution instruction](12-FACTORY-START-PROMPT.md). This package defines the complete production application to implement, with selected visual source, business decisions, reference contracts, tests and Windows deployment requirements. It is not a claim that the production application has already been built.

## Read and execute

1. [Source authority and final rules](00-SOURCE-AND-DECISIONS.md) and [all Q&A decisions](references/handoff-qa-decisions.json).
2. [BRD](01-BRD.md), [PRD](02-PRD.md), [screens](03-SCREEN-SPECIFICATION.md), [pricing](06-PRICING-AND-FORMULA-RULES.md).
3. [HLD](04-HLD.md), [LLD](05-LLD.md), [API contract](contracts/openapi.json), [database reference](contracts/schema.sql), [entity dictionary](contracts/entity-dictionary.md), [ADRs](07-ARCHITECTURE-DECISIONS.md).
4. [Implementation sequence](08-IMPLEMENTATION-PLAN.md), [acceptance](09-ACCEPTANCE-AND-TEST-PLAN.md), [resolved decision register](10-OPEN-DECISIONS-AND-GATES.md), [traceability](11-TRACEABILITY.md).
5. [Windows deployment](deployment/WINDOWS-SERVER-HANDOFF.md), [non-secret configuration example](deployment/configuration.example.json).
6. [Selected Emerald visual reference](design/emerald-reference/BUSINESS-PRECEDENCE.md), [visual contract](design/emerald-reference/docs/REFERENCE-CONTRACT.md), [designer reader](design/emerald-reference/handoff/index.html), [Contacts revision](design/emerald-reference/handoff/CONTACTS-REVISION.md).

Open index.html for the combined offline reader. COMPLETE-SPECIFICATION.md is generated from the numbered sources. The selected design directory includes source/lockfile, visual design contracts, licensed fonts/icons, printable PDFs and historical screenshots/evidence. Runtime dependencies/build output are excluded; install from its lockfile only to preview the demo. Its state logic is not the production business implementation.

## Final agreed operating scope

Administrator plus multiple dealer accounts; no email recovery or public signup. Generic revocable API keys default to ordinary business access. Multiple own issuers with separate financial-year DO/PF numbering. Reference Rate, outright and spot sales/purchases; manual exchange/duty values; editable tax profiles. Customer allowance is advisory per nickname, using signed manual company money balances and zero for missing contributions. Supplier payment has no customer allowance.

Separate original bookings, partial supplier requests, physical bars, delivery portions and receipt. Booking cancellation retains history; unissued selection changes need no user-facing history. Automatically unwind issued dependency steps; wait for external-tax-invoice cancellation confirmation before releasing its bars. Same-company/same-metal sale/buyback offsets close matched quantity without physical or money effects.

Silver shortages are priced entirely or carried entirely. Extra delivered/received weight automatically uses eligible same-company/relationship carried credit before any remainder is priced. Credit application occurs at delivery settlement, not commercial booking repricing. Rate/treatment may be pending with warnings. Adjustment tax is handled by accountant/Tally; no automatic money-balance updates. Whole-INR rounding uses nearest with exact half toward zero and visible round-off.

Start fresh with manual backdated opening entries. Deploy to existing Windows Server2019 VPS, HTTPS domain supplied later. Seven-day backups stay on that VPS;15minute/4hour targets apply only when backup storage survives. There is no off-server disaster recovery. Signed bill pending and payment warnings do not block processing.

## Authority and historical material

Final confirmed Q&A and numbered specification override older visual business examples, generic prototype controls, copied historical gates and source scripts. Appearance follows the selected Emerald reference, extended consistently for administrator/issuing-company controls. Preserve the approved navigation/tree structure and latest company phone requirements.

Raw supplied specifications/scripts and provenance are included under references/historical-source; scripts there are inactive evidence, never setup commands. The legacy screens/ demonstration and earlier quality reports remain historical reference only; their payment approval blocks, partial-shortage controls and gated carry examples are superseded. Never deploy either demo as the production application.

## What remains for implementation

Business Q&A is captured; the developer should make ordinary engineering decisions, pin compatible dependencies and implement all required vertical slices. Actual domain/DNS, VPS access, first admin password and business details/opening entries are deployment inputs, not unresolved business rules. Exceptional edits to already issued/confirmed outcomes remain a later SOP by user request; preserve established facts and do not invent a complex workflow.

Production completion requires actual application source, migrations, Windows installation/update/reset/backup/restore scripts, full UI/API/storage paths and recorded passing acceptance/security/concurrency/formula/PDF/restore evidence. Package checks and demo tests are not that evidence. See quality/FINAL-HANDOFF-VERIFICATION.md for checks performed on this input package.
