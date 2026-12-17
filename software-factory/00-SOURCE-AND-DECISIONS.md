# Source authority and final business baseline

Package version: 1.4 | 7 November 2026 | Build specification, not implemented production software.

## Authority and reading order

1. Confirmed user answers Q1â€“Q60 in [the packaged decision record](references/handoff-qa-decisions.json), with later answers superseding earlier conflicting statements. Q40/Q48 replace the earlier single-operator assumption; Q12â€“Q18 replace payment approval blocks; Q20â€“Q30 replace physical-carry gates and partial current-shortage treatment.
2. This baseline and numbered BRD/PRD/screen/pricing/technical/acceptance documents, reconciled to those answers.
3. Selected Emerald visual references under design/emerald-reference, for appearance, responsive anatomy and assets. Their copied historical business text and demonstration state do not override final business rules.
4. Supplied consolidated v1.7, older v0.1 and workbook evidence only where compatible with the above. [Source provenance](references/source-provenance.json) identifies the included labelled historical archive under references/historical-source; raw historical scripts are not setup instructions.

COMPLETE-SPECIFICATION.md and index.html are generated reading copies. Edit numbered sources, update the contract generator, regenerate contracts/reader/archive, and verify their consistency. Generated contracts express requirements; a conflicting generated schema is a defect to reconcile, not authority to change business rules. Earlier review/browser reports are dated historical evidence.

## Accounts and deployment

One administrator manages multiple dealer accounts. Dealers have equal ordinary business access. Administrator login controls account/password/key/security administration. Passwords and API secrets are hashed; local protected admin-reset utility and credential file require no email. Never ship a known default production password or readable password file. API keys default to all ordinary business operations, with dealer-selected expiry or no expiry and immediate revocation; they cannot administer human accounts/security.

Deploy on the user's Windows Server 2019 dedicated VPS with HTTPS. Domain is supplied later in deployment configuration. Use PostgreSQL, server-private files and a durable document worker; managed cloud services, S3 and Linux are not prerequisites. Retain automated database/document backups seven days on the same VPS. Target RPO15 minutes/RTO4 hours for failures where backup storage survives and demonstrate restoration. Total VPS/storage loss has no recoverability guarantee under this explicitly chosen backup arrangement.

## Trading and physical invariants

The complete agreed phase one is required, including spot SALES and PURCHASES, Reference Rate plus premium/discount, outright, accounts, documents and all ordinary domain APIs. No historical spreadsheet migration: manually enter dated opening records and retain spreadsheets outside the application as historical reference. Opening dates can precede go-live; retain enteredAt and actor separately.

Preserve original commercial bookings, pricing lineage and dated fulfilment portions. Remaining quantity is derived, with confirmed receipt and matched commercial-offset quantity separately visible; offset is not physical delivery. Selecting/reserving a portion does not confirm receipt. Only explicit matched receipt does; no date-driven completion. Nominal-only receipt is supported with missing-detail warning; later bar reconciliation or late weight treatment never repeats nominal completion. No physical bar can have two active allocations, including concurrent requests. Supplier requests precede packing lists/DOs; incoming supplier documents do not generate outgoing sales documents or establish stock availability by themselves.

Commercial cancellation affects outstanding quantity only and retains booking history. Unissued delivery selections can change or disappear without user-facing selection-change history. The system unwinds affected issued workflow dependencies in reverse order. An external Tally tax invoice requires operator confirmation of accountant cancellation before affected bars are released. Confirmed physical facts are preserved. Exceptional editing of issued/confirmed outcomes is deferred to a later SOP; do not invent unrestricted rewriting or build a complex extra approval workflow.

A buyback is a separate purchase at its agreed price. Dealer explicitly links same-legal-company/same-metal undelivered sale and purchase quantities, fully or partly, as Closed by offset. Preserve both prices; no bars, receipt, stock movement or automatic money adjustment is created. Ordinary offset entries can be edited, recalculating both remaining quantities transactionally.

## Money, identities and documents

Every customer nickname contains separate legal companies. Enter dated signed remaining money balances by legal company; payments and weight-adjustment instructions never recalculate them. For CUSTOMER allowance display, sum signed balances under the nickname; a missing company value contributes zero to this aggregation while its missing source remains identifiable. Default allowance INR100000 is editable per nickname. All payment/allowance status is advisory, including missing payment or an exceeded limit; no separate approval or known-shortfall issue/release block. Supplier payments have no customer-allowance warning. This nickname aggregation does not merge legal-company records or silver accounts.

Multiple own issuing companies have independent details and separate DO/PF sequences for each Aprilâ€“March financial year, e.g. DO/2026-27/0001. Cancelled numbers never recur. A document group has one own issuer, one counterparty legal company and one logistics company; multiple fixed booking rates may appear. DO precedes pro forma; external tax bill/signed attachment may follow with pending warning and no processing block. Issued document snapshots retain historical details/logo, rates, formula and template versions.

Nickname/company contacts preserve the latest Emerald Contacts requirement: each legal company has a valid international WhatsApp/trade-confirmation phone, which may be shared by companies and is not an identity key. This is contact metadata; no message-sending integration is required.

## Silver credit at delivery, not commercial repricing

Separate CUSTOMER and SUPPLIER silver accounts by legal company. Keep nominal booking quantity and original booking price unchanged. For a customer, an actual-shortage credit means we owe the customer; for a supplier receipt shortage, the supplier owes us. A current shortage must be priced entirely or carried entirely; no part-price/part-carry choice. Treatment/rate may remain pending with visible warning and processing continues.

For extra actual weight, automatically consume available same-company/same-relationship carried credit first. Price only excess beyond that credit; pricing is mandatory but may be pending while a rate is absent. Example: old customer credit1kg, new nominal30kg/actual30.5kg leaves credit0.5kg and no money adjustment. Actual31.5kg consumes1kg and prices0.5kg. Supplier flow mirrors this. Apply/post weight effects only once at confirmed receipt or once later when physical facts and treatment are known. Pre-receipt summaries are projections. Preserve source allocation/capacity/concurrency checks so credit cannot be used twice.

Dealer supplies adjustment INR/kg rate and chooses current pro forma or separate later settlement. Adjustment tax belongs to accountant/Tally, not an automatically taxed app calculation. Manual money remains unchanged. Existing carried weight may also be priced later by agreement, including year-end; earlier confirmed full/partial source-linked later pricing remains distinct from the all-or-nothing treatment of a new shortage. Dated opening weight is entered manually with direction in words.

## Pricing and engineering defaults

Spot quotes and spot premium/discount are USD/troy ounce for both metals, before INR conversion. USD/INR and duty are entered manually. Preserve workbook constants and explicit pricing bases from06; include spot sale/purchase fixtures. Trade GST/TDS rates/applicability start from the supplied business configuration and are editable; initial outright sale/purchase excludes TDS. These settings are user business instructions, not a legal/tax certification. Monetary calculations use Decimal, full internal precision and final nearest-whole-INR rounding; an exact half rounds toward zero, including negatives. Show round-off separately. Physical kg and price units remain explicit; never round intermediate unit prices to whole INR before multiplication.

Modular monolith, shared UI/API services, PostgreSQL transactions, private Windows paths and durable jobs are implementation defaults. Use UUIDs, decimal-string API values, optimistic versions, transport idempotency and permanent receipt evidence uniqueness independent of credentials. Framework/runtime versions are an engineering kickoff selection: verify Windows2019 compatibility and supported versions, record exact versions and file ownership, then build vertical slices. Do not ask the user to choose ordinary libraries. No public signup, bank/Tally integration, exchange execution, automatic accounting balance, extraction engine or external client messaging/orchestration is included.

## Handoff completion

Q&A business decisions are resolved into the specification. Actual server credentials, domain/DNS, business identity/logo and initial real entries are deployment/operator inputs; placeholders do not justify claiming live deployment. Business configuration remains editable. The developer must deliver production implementation and execute acceptance, security, concurrency, financial fixture, PDF, Windows installation and restore checks before claiming production readiness. This ZIP is the complete input to that work, not proof that it has already happened.
