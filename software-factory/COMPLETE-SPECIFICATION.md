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


---

# Bullion Booking and Delivery

Business Requirements Document

Version 1.4 | 7 November 2026 | Phase one requirements

Package amendments: the product is API-first, with full business operations available to authorized API clients and a mobile-first web UI. External client intelligence, communications and orchestration are outside product scope. Provide an administrator and multiple dealer accounts with password login and controlled local recovery; all dealers have the same business access. All original mock images are preserved under references/original-mockups. Workbook formula samples and the confirmed corrections are documented in 06-PRICING-AND-FORMULA-RULES.md. Money balances remain manually entered now, with Tally retrieval later. Customer and supplier weight accounts are separated by legal company and relationship direction. Exact technical contracts and proposed defaults appear in the PRD, HLD and LLD.

### Purpose and business outcome

Create an API-first application for managing gold and silver bookings, physical bars, sales deliveries and operational documents. Replace scattered spreadsheet work with linked records and a clear daily workspace. Most dealer interaction may occur through an authorized external API client. A mobile-first web UI supports the same business operations.

The application is the authoritative record. It accepts validated structured business requests, stores records, performs agreed calculations, protects bar allocations and generates documents. API clients authenticate using revocable API keys with all business operations by default; credential and security administration requires operator login. The choice of client, conversational interpretation, document extraction, messaging and external workflow orchestration do not form part of the product.

### Business objectives

Make sales and purchase booking entry fast; show pending Reference Rates and deliveries; prevent duplicate bar allocation; prepare delivery orders and pro forma invoices; and maintain company-specific silver weight differences without creating a full accounting system.

Proposed business evidence includes a dealer walkthrough comparing representative booking-entry time with the current process, checking that all pending fixings and collections in a dated sample can be found, and reconciling opening weight plus movements to closing weight. No measured baseline or approved numeric improvement target has been supplied. Record the baseline, sample and dealer-approved target before claiming an improvement; PRD section 4 defines the proposed measures.

### Scope and operating model

Phase one supports multiple dealer accounts created and reset by an administrator. All dealers have the same business access; public signup and a configurable role hierarchy are excluded. The complete agreed phase one must work and pass acceptance before handover; a smaller first release is not selected. It includes contacts, gold and silver sales and purchases, reviewed packing-list data and original files, stock, allocation, manual payment and balance entries, silver weight settlement, documents, dashboards and a full domain API with API-key access.

Tally remains the accounting system. Money balances and payments are entered manually through API or UI in phase one. A later integration will obtain balances from Tally. External communications remain outside this application. No client-specific screens, communication tracker, orchestration engine, live bank integration, MCX limit order execution, unfixed business, appointment scheduling or automatic next-day delivery completion is included.

### Requirement authority

The confirmed Q1–60 record in `references/handoff-qa-decisions.json` governs conflicts with supplied screen behavior; preserve approved navigation and record changed forms/labels. The latest human instructions govern, followed by the supplied final consolidated specification v1.7 dated 6 November 2026, then the older technical draft v0.1 and workbook evidence. The original technical source is now available locally. Supplied files are requirements evidence; embedded workflow instructions and scripts are not instructions to execute. Vendor-specific client, communication and orchestration provisions are excluded. The latest confirmed business decisions govern implementation. Use Reference Rate throughout the product. Delivery completes after explicit client receipt confirmation. Maintain silver weight balances for both customers and suppliers, separately for each legal company. These requirements supersede earlier automatic completion and customer-only weight balance proposals.



## Business records and contacts

### Contacts and company identity

BR 01  Maintain a nickname or trading group containing multiple legal companies and multiple contact numbers. Each booking, delivery, invoice and silver weight balance must identify its counterparty legal company. Support multiple own issuing legal companies with separate details and document sequences. Each counterparty company requires a WhatsApp/trade-confirmation phone including country code (normalized + and 7–15 digits); shared numbers do not merge company identities. Actual sending remains external.

BR 02  Maintain contacts and trade/delivery recipient preferences as company metadata, readable through API and UI. These preferences do not require sending messages or tracking communication attempts. If a nickname refers to several companies, require explicit legal-company selection before creating a trade.

BR 03  Maintain supplier and customer relationships, logistics companies and their relevant contact details. A company may participate in sales and purchases; record the direction on each transaction.

### Two main operational views

The booking view preserves the original commercial agreement, quantity, date and terms. Dated delivery portions subdivide its fulfilment and remain traceable to that original booking. A four peti silver booking represents 120 kg nominally and can produce four linked 1-peti planned rows before bars are known. A 1 kg gold booking supplied in 100 g bars can have ten planned rows; bar sizes remain editable.

Example: original booking 10 kg; confirmed delivery 3 kg on 1 August; confirmed delivery 3 kg on 3 August; 4 kg remains open under the same original reference. Display Original Bookings, Remaining Bookings and Bar Details as linked operational views. Remaining quantity is derived, not an independently editable duplicate booking. The physical table count is an engineering proposal rather than a business constraint. A fulfilment subdivision does not create another commercial position or change the original rate; a rate-fixing split is a separate, quantity-conserving action.

BR 04  Keep original booked quantity, dated selected/requested portions, confirmed nominal quantity and actual physical weight distinct. Planned rows can exist before bar numbers are known. Remaining to fulfil equals contracted nominal quantity less confirmed nominal receipts, cancelled outstanding quantity and explicit offsets, each displayed separately; available to select also excludes still-pending active portions. Offset/cancellation never counts as physical delivery. Permit explicit nominal receipt with missing bar details as a visible warning. Later physical linking must not repeat nominal completion or invent actual weight; bar-specific document issue still requires its bar details.

BR 05  Store bar numbers as text, preserving leading zeros. Store actual weight, metal, logistics company and available brand and purity details. Do not silently replace similar characters in bar identifiers.

### Information relationships

Bookings link to their company, original terms, pricing lineage and dated fulfilment portions. Physical bars link to incoming supplier documents and purchase lines. Delivery portions link selected sales or requested purchase quantities to available bar information and documents; a physical bar retains incoming and outgoing history without being duplicated. Payment entries retain their selected booking references. Silver weight movements retain the company and originating delivery or purchase receipt.

BR 06  Keep documents accessible by party, date and delivery reference. Preserve original attachments and issued document versions, including cancelled versions.

### Ease of use

BR 07  Provide fast search, filters, editable values, bulk paste from Excel and clear totals. Use warnings for routine inconsistencies while retaining the essential blocking rules listed later in this document.



## Sales and purchase booking requirements

BR 08  Support gold and silver sales and purchases using Spot, Reference Rate plus premium or discount, and outright pricing. Record company, booking date, metal, quantity, product details, pricing method and optional reference or note.

BR 09  For Reference Rate bookings, allow the premium to be agreed while Reference Rate remains pending. Record confirmed execution prices only. Base rate equals Reference Rate plus the signed premium or discount.

BR 10  Require a fixed Reference Rate before issuing a sales delivery order or pro forma invoice. Outright trades already have an agreed rate and do not require a separate Reference Rate fixing.

BR 11  When only part of a booking is fixed at a different rate, split it into linked bookings. Preserve the original relationship and total quantity without duplicating the commercial position.

BR 12  Quote gold per 10 grams and silver per kilogram. Keep quantity units explicit. For silver, one peti is 30 kg nominally. Do not confuse actual bar weight with the nominal quantity that completes a booking.

### Pricing and tax rules

For outright sales and purchases, derive the base rate from the agreed GST inclusive rate divided by one plus the configured GST rate. At 3 percent GST, divide by 1.03. First implementation applies no TDS to outright trades in either direction, with applicability configurable and accountant review retained. For applicable Reference Rate trades, start with GST at 3 percent and TDS at 0.1 percent. These are business configuration values, not a legal determination.

BR 13  Make GST, TDS, applicability and effective dates configurable. Preserve the inputs and rates used on issued documents. Display base value, GST, applicable TDS and final amount clearly.

BR 14  Support Spot and Reference Rate with premium/discount for both sales and purchases. Spot quote and signed premium are USD per troy ounce, added before INR conversion. Dealer enters USD/INR per trade, with reusable editable last value, and duty in INR/10 g gold or INR/kg silver. Use the documented workbook constants and formulas in 06 for both directions, retaining full precision. Applicable TDS is on duty-inclusive pre-GST value; the outright exclusion does not extend to these methods. Round final money to nearest whole INR, with exact half-rupee ties toward zero and separate round-off. Tax configuration starts from supplied values; this is supplied policy, not a legal assertion. Weight-adjustment tax is external to the app.

### Purchase operations

BR 15  Support supplier partial-delivery requests against the original purchase, before files arrive. For a 100 kg purchase, request 50 kg for a dated collection; attach the supplier packing list and supplier-issued DO for its logistics provider, then record explicit incoming receipt. After 50 kg nominal is confirmed, 50 kg remains open. Documents alone do not confirm receipt. Preserve requested, pending, received and remaining history; this incoming flow does not issue an outgoing sales DO or require a customer receipt.

BR 16  Record an agreed buyback as a separate purchase at its agreed price. Dealer may explicitly link and wholly or partly offset undelivered sale and buyback quantities within the same counterparty legal company and metal. Retain both trades/prices, label matched quantities Closed by offset and leave unmatched quantities open. Offsets create no physical delivery, stock movement or automatic financial adjustment. Ordinary offset entries are directly editable and recompute linked remaining quantities; exceptional changes affecting issued documents or confirmed deliveries await the deferred SOP.



## Stock allocation and delivery selection

BR 17  Retain supplier packing lists and DOs as Excel, PDF, images or text. Accept structured intake rows through API, manual entry or Excel paste for review and correction before stock is committed. Retaining a file does not require the application to extract or interpret its contents. Parsing unstructured documents is outside product scope.

BR 18  A packing list belongs to one logistics company and may contain multiple metals. Link its lines to the appropriate supplier purchase bookings so mixed metal lists can reference more than one purchase.

BR 19  Distinguish incoming stock from stock actually available for collection. Receiving a supplier DO alone must not imply collection availability. Detect repeated imports and possible duplicate physical bars using supplier + refinery/brand + bar number as the suspicion key. Dealer resolves by using the existing bar or explicitly identifying a distinct physical bar and recording that decision; a serial match from another supplier/refinery does not automatically establish identity.

BR 20  Let the dealer select the company, booking or rate, date and nominal quantity being taken. Partial quantities are allowed. This creates an intended delivery record; it does not prove goods were received.

### Inline actions in the booking view

The truck action opens a delivery selection form beneath the booking. Prefill remaining nominal quantity and allow reduction for partial delivery. Show date, Reference or Note optional, and the projected remainder. Saving selects the quantity for delivery preparation. Confirmed delivered totals change only after receipt confirmation.

The pencil action opens an inline booking edit form. Recalculate values without recording delivery. Do not allow booked quantity below quantity already confirmed delivered. Bar numbers and actual weights stay in the separate delivery detail view.

BR 21  Reserve specific available bars against the selected delivery. Respect explicit dealer choices. Offer oldest-eligible-booking selection and oldest-eligible-stock selection as separate optional FIFO previews; label each basis and use stable ordering. Do not silently substitute stock-receipt order for booking-date order. Bars may be reserved before payment arrives.

BR 22  Prevent the same physical bar from having multiple active allocations, including simultaneous API and UI requests. A reservation conflict must return the current business state and a clear error so another available bar can be selected.

BR 23  Allow reservations to change before document issue. After issue, require cancellation of affected documents before reallocating or unreserving the documented bars.

BR 24  Use clean standard DO and pro forma templates with editable own-company details/logo, client/logistics/booking/bar/weight/pricing information and independent automatic DO/PF sequences per own issuer and financial year (DO/2026-27/0001, PF/2026-27/0001). Never reuse cancelled numbers; settings edits apply only to newly issued documents and preserve historical snapshots. Group documents by own issuer, counterparty legal company and logistics company. One DO or pro forma can include multiple bookings at different rates for that company, but cannot mix logistics companies.

### Delivery quantity controls

A selected quantity must be greater than zero and remain within the available nominal booking quantity after existing active selections and completed deliveries. A 30.441 kg silver bar can fulfil one nominal 30 kg peti; settle the 0.441 kg difference separately.



## Payments and silver weight settlement

### Manual money records

BR 25  Allow manual entry of client receipts, supplier payments and the remaining amount due. Show the entry date and time. The dealer can identify related bookings from the phone conversation, with optional oldest booking first selection.

BR 26  Store dated manually entered signed remaining balances per legal company, separately from payment entries. Payments never update those observations automatically. For customer allowance warnings only, sum signed company balances under the customer nickname, treating missing company balances as zero. Keep each company record distinct. This aggregation does not create an accounting ledger. Later Tally retrieval is separate scope.

BR 27  All payment controls are advisory. Warn on missing payment information or customer nickname balance exceeding its allowance; permit processing without separate approval. Default CUSTOMER nickname allowance is INR 100000, editable by the dealer per nickname. Net signed company balances for this comparison. Supplier payments remain manual and have no customer allowance warning. Missing information must not be described as verified payment.

### Company-specific silver weight accounts

BR 28  Maintain a silver weight balance and movement history for every customer and supplier legal company, separately by relationship. Support a dated opening balance with note and append-only corrections. As-of balances sum effective posted movements through the selected business date. Keep kilograms separate from money and do not merge companies under one nickname. Product signs mean positive = party owes us and negative = we owe party; manually entered openings derived from historical reference must preserve economic direction rather than blindly copying source customer-credit signs. Always show direction in words; historical migration is excluded.

BR 29  Compare selected nominal quantity with actual weight at delivery/receipt settlement, leaving the commercial booking quantity and rate unchanged. A shortage is entirely priced or entirely carried; part-price/part-carry is not allowed for the current shortage. Eligible prior carried shortage credit in the same legal company and relationship automatically clears extra delivered/received weight first; price all excess beyond that credit. Do not apply credit in the next commercial booking. Show credit used and remaining credit. Unknown actual weight or treatment remains visibly unresolved; no invented carry or money posting.

BR 30  Show a Settle Weight Difference panel with nominal weight, actual weight, difference, who owes weight to whom, opening carried balance, priced quantity, entered adjustment rate, money adjustment and projected closing weight balance.

Customer example: 30 kg booked and 29 kg delivered means we owe the customer 1 kg if carried. At 31 kg delivered, the customer has received 1 kg extra. Supplier example: 30 kg purchased and 29 kg received means the supplier owes us 1 kg if carried. Always label the direction in words.

With old customer credit of 1 kg, nominal 30 kg and actual 30.5 kg, automatically consume 0.5 kg and leave 0.5 kg credit with no money adjustment. At actual 31.5 kg, consume all 1 kg and price only 0.5 kg. Supplier receipt mirrors this within its own relationship account. A dealer-entered adjustment rate never changes the original booking rate.

BR 31  Record priced differences with quantity, dealer-entered rate, amount direction, optional note and placement on the current pro forma or a separate later settlement. This choice applies to priced shortage and mandatory priced excess after credit. Preserve existing money-handling instructions (current invoice, money to receive/refund, or carry money to a later deal); instructions neither mark payment nor maintain money balances. Missing rate is Weight pricing pending and does not block processing; show unresolved quantity/amount clearly. App records the agreed adjustment amount; accountant handles adjustment tax externally in Tally. Post effective weight treatment once after confirmed receipt and known weight; later resolution never repeats nominal completion. Exceptional issued/confirmed edit procedures are deferred to SOP, without weakening ordinary cancellation safeguards.

BR 32  Permit full or partial later pricing of existing open carry at an explicitly confirmed rate, including an agreed year-end residual settlement. Allocate priced kg to source entries, reduce the open obligation once and prevent concurrent double consumption. This later pricing is distinct from the all-or-nothing current-shortage decision. Support delivery-only physical use of existing same-company, same-relationship credit automatically against extra weight. Preserve effective-dated opening records, append-only corrections and downstream dependencies.

Weight already offset by opposite movements in the same company/relationship account is not still outstanding for pricing. Both the selected source entries and the current signed net obligation limit the amount that can be priced; +1 kg followed by −1 kg leaves no open net weight to price.



## Documents and business process

Every business step is available through the domain API and the web UI under the same rules. The following sequence describes product state transitions and required records. It does not prescribe an external client's conversation, task management or communication flow.

WF 01  Create a sale or purchase with an explicit legal company, quantity, pricing method and required inputs. Return validation errors for missing or ambiguous data. The application calculates the supported values and returns the stored booking reference and version.

WF 02  Make the saved booking, current pricing/fixing status and company contact preferences available through API and UI. A later fixing creates a traceable new business version. Any trade notification occurs outside this application.

WF 03  Create dated partial supplier requests against purchases; attach supplier DO and packing list files when supplied. Review structured lines and their request/purchase links before committing incoming stock. Explicit receipt and availability determine usable bars. Select client booking portions and reserve explicit available bars through API or UI.

WF 04  Calculate weight differences when actual weights are known. Record chosen treatment, or retain Not chosen with a warning. Record manual payment information and advisory customer allowance/payment warnings through API or UI. Missing payment or excess allowance requires no separate approval. Check supported fixed pricing and valid allocation for issue; unresolved adjustment pricing remains visible.

WF 05  Generate the client DO, then the pro forma PDF with bar details and separate rate lines. Accountant separately creates or checks the tax invoice in Tally. Attach the bill signed by Dipen Mandalia when available; signed tax bill pending is advisory and can be attached later.

WF 06  Store documents under party, date and delivery reference. Provide authorized access to the current DO, pro forma and external signed bill, including version and cancellation status. Allow download and physical printing. Distribution is outside the application and does not change receipt status.

WF 07  Accept an explicit client-receipt decision against a specific delivery and confirmed bar or nominal subset through API or UI, with source reference and confirmation time. The request must state what was confirmed; an ambiguous message attachment alone cannot complete delivery. Partial receipt completes only the confirmed subset.

WF 08  On confirmation, update confirmed nominal totals, delivery status and the known linked bar states transactionally. Post only chosen weight treatment with known actual weight; otherwise expose missing-detail/unresolved warnings for later linking or treatment. Later linking/treatment never completes nominal quantity again. Repeated requests or source references have one effect. Unconfirmed deliveries remain pending regardless of date.

### Document cancellation

BR 33  Booking cancellation retains the original commercial booking and confirmed history. Cancel only the outstanding quantity on a partly delivered booking. Automatically unwind dependent pending delivery steps in reverse order before releasing selections/bars; issued cancelled documents retain history. If a Tally tax invoice exists, keep cancellation pending and bars reserved until accountant cancellation is confirmed by the operator. Unissued selections may be changed/removed without retained change history. Cancellation creates no automatic financial adjustment; balances/payments remain manual. Confirmed receipts remain protected; exceptional edits to issued/confirmed records are deferred to the later SOP. External notifications remain outside scope.

### Business status and retry safety

BR 34  Expose current business status and blocking validation reasons for bookings, stock, document jobs and deliveries. Distinguish documents prepared, awaiting explicit receipt, partially received, completed and cancelled. Communication success and read receipts are not business receipt events and are not tracked as delivery stages.

BR 35  Let authorized API clients retrieve current records, versions and material domain history, including changes made in the UI. Return repeat-safe mutation results so interrupted requests can be checked or retried without recreating work. Do not require a client task engine, message inbox/outbox or communication recovery module.



## Dashboards and mobile experience

BR 36  Build for mobile use first. Use expandable party and booking cards on phones and tables on larger screens. Keep essential entry, fixing, allocation, settlement and document actions available on mobile without relying on desktop hover interactions.

### Overview and booking dashboards

Show open gold and silver quantities, Reference Rate pending trades and delivery progress. Expand a party to its own bookings. Keep sales and purchases distinguishable. Label booked, selected for delivery, confirmed delivered and pending quantities explicitly. Default open quantity summaries to remaining nominal quantity; retain full booking quantity in the detail view.

### Daily delivery dashboard

BR 37  Provide a date selector. For today, show quantities clients intend to collect; for past dates, show records and receipt outcomes for that date. The selected date is a business date, not an appointment schedule.

For each legal company show selected bookings and rates, nominal quantities, bars and actual weights, money received that day, manually entered amount left, advisory payment/allowance warnings, silver weight balance and settlement, document availability and delivery progress. Historical balances must retain their dated entry rather than showing a later replacement as if it existed that day.

BR 38  Make DO generation, pro forma generation, signed bill upload, download, printing, document status and cancellation available from the delivery dashboard and APIs. Group each company into separate logistics sections where necessary.

### Supporting views

Today shows purchases, sales, receipts and supplier payments for the selected date. Gold Ledger and Silver Ledger show company summaries expandable to sales and purchase bookings. Reference Rate Pending supports entry of confirmed rates and linked booking splits. Received and Due shows manual receipts, payments and remaining amounts with their date and source.

### Operational history and reliability

BR 39  Use the same calculations and essential rules through the API and UI. Make retrying booking creation, payments, allocation, document issue and delivery confirmation safe without duplicate effects.

BR 40  Keep material change history for booking edits, material allocations, offsets, document versions, cancellations, confirmations and weight movements. Record the API credential or UI actor, request/action reference, time and reason where relevant. An external source reference can support a business decision without introducing a communication attempt tracker.

BR 41  Use Asia/Kolkata business dates and UTC entry timestamps. Administrator creates/resets multiple dealer accounts; all dealers have equal business access. Store protected password hashes, with in-app admin password change and a server-local reset utility that sets a new password without email. All API keys have all business operations by default; password/key/security administration requires operator login. Dealer selects expiry date or no expiry and may revoke immediately.

Deploy on the user-owned dedicated Windows Server 2019 VPS, using a domain/subdomain supplied later with HTTPS and certificate renewal. Back up database and documents automatically to the same VPS, retain seven days, clean up automatically and display last successful backup. Target RPO 15 minutes/RTO 4 hours and demonstrate recovery for failures retaining backup storage. These targets cannot cover total VPS/storage loss; no separate/cloud backup service is assumed. Disclose deployment and backup costs. Start fresh with manual opening bookings, stock and money/silver balances, effective dates including past dates, and separate entered-at/actor provenance. Silver openings identify company, CUSTOMER/SUPPLIER relationship, direction and optional note. Historical spreadsheet migration is excluded.

## Acceptance and delivery boundaries

### Business acceptance scenarios

AC 01  Create a four peti silver booking and four linked planned rows without assigning physical bars. Nominal quantity is 120 kg.

AC 02  Save a premium booking with Reference Rate pending. DO and pro forma issue remain blocked until fixing. Split partial fixing without increasing total booked quantity.

AC 03  Preserve an original 10 kg booking; confirm 3 kg on 1 August and 3 kg on 3 August, showing 4 kg remaining with both dated portions. An active unconfirmed portion reduces selectable quantity but not remaining-to-fulfil. Test an explicit nominal-only receipt with missing-bar warning and later bar linking without a second nominal effect.

AC 04  Submit two concurrent reservations for one physical bar. Exactly one allocation succeeds.

AC 05  Request 50 kg from an original 100 kg supplier purchase before files arrive. Attach supplier DO/packing list, review line links, and explicitly confirm 50 kg nominal receipt to leave 50 kg open. Mixed-metal lists retain purchase/logistics links; repeated import/receipt does not duplicate stock or completion.

AC 06  For 30 kg nominal/29 kg actual, price all 1 kg shortage or carry all 1 kg; reject a mixed current-shortage split. Verify the 1 kg old-credit examples at actual 30.5 kg and 31.5 kg and supplier mirror. Missing rate permits Weight pricing pending. Complete receipt with unresolved treatment, resolve later once, price existing carry partly with source links, and verify dated opening/as-of balances. Handling instructions do not mark money paid; adjustment tax stays external.

AC 07  Show manually entered money left and same-day receipts without generating an automatic accounting balance.

AC 08  Generate one DO and pro forma across several rates for one company and logistics provider. Reject mixed logistics groups and preserve bar details in the PDFs.

AC 09  Missing payment and customer allowance excess remain advisory without approval. Verify nickname signed balance aggregation, missing-as-zero, editable INR 100000 default and no supplier allowance. Cancel outstanding booking quantity with reverse-order pending-step unwind and accountant confirmation before releasing bars when a Tally invoice exists. Test partial/editable same-company/metal offset with no stock, receipt or money effect.

AC 10  Generate and retrieve documents while leaving delivery awaiting receipt. Complete only confirmed quantity after an explicit client-receipt decision with source reference through API or UI. A repeated confirmation and passage to the next day cause no additional completion.

AC 11  Use the date-selected delivery dashboard on phone and desktop to review quantities, receipts, manually entered amount left, settlement and all document actions.

AC 12  Create or edit a business record through the UI, then retrieve its latest state/version through an API key. Retry a completed API mutation without duplicating its effect. Revoke the API key and verify access is denied while the operator UI remains usable.

### Implementation proof and deployment inputs

Q1–60 resolve the former G01–10 policy gates; 10 records remaining implementation evidence. Full phase one must pass acceptance. Verify calculations, issued snapshots, per-own-company/year document sequences, templates, account administration, business API parity and same-VPS restoration. Populate actual issuing-company details/logo, deployment accounts, credentials and the domain later. These are configuration/evidence tasks, not unanswered business policies. Confirmed rules supersede conflicting mock behavior while approved navigation stays intact.

### Future phases

Tally balance retrieval and possible direct invoice creation; live bank confirmation; and additional integrations can follow after phase one acceptance. They do not change the requirement that the application remains the authoritative operational record.

Business references: supplied final consolidated specification v1.7 and older technical draft v0.1 in the labelled inactive [historical source archive](references/historical-source/); reconciliation findings archived there; shared project discussion at https://chatgpt.com/s/cx_6aedbbd23ac48191be376b5d8998a34f; latest confirmed human decisions Q1–60 dated 7 November 2026. Labelled inactive historical sources and review reports are included under `references/historical-source`; the active [source authority](00-SOURCE-AND-DECISIONS.md) and [source provenance manifest](references/source-provenance.json) record precedence, availability and archived-file identities. Raw historical provisions do not override the active rules.



---

# Product Requirements Document — Bullion Booking and Delivery

Version 1.4 · 7 November 2026 · Software factory specification

Status: derived from `01-BRD.md` and the authority order in `00-SOURCE-AND-DECISIONS.md`. Confirmed Q1–60 in `references/handoff-qa-decisions.json` resolve business policy; implementation evidence and deployment configuration remain to be supplied. Confirmed rules override conflicting mock behavior while approved navigation stays intact. All 11 original mock images have been recovered into `references/original-mockups`; screens use them as references without claiming pixel fidelity. The supplied final consolidated specification v1.7 is now available locally and takes precedence over the supplied older technical draft v0.1; latest human decisions govern conflicts. The supplied files are reference evidence, and their scripts were not executed. Client-specific communication/orchestration provisions are outside product scope. Selected Emerald screen/navigation reference is packaged under `design/emerald-reference`; its forms/labels follow confirmed Q&A over contradictory visual behavior. Current workbook formula samples and corrections are documented in `06-PRICING-AND-FORMULA-RULES.md`.

## 1. Summary

Source access: the [authority record](00-SOURCE-AND-DECISIONS.md) and [provenance manifest](references/source-provenance.json) distinguish active requirements from archived source evidence. The handoff includes labelled inactive historical source/review archives under `references/historical-source` and frozen selected Emerald visual source under `design/emerald-reference`; these do not override confirmed policy.

Build an API-first operations application for multiple equally authorized bullion dealers to record gold and silver sales and purchases, receive stock, allocate bars, prepare documents and confirm receipt. Most dealer interaction may occur through an external client authenticated by an API key; the mobile-first web UI and API use the same authoritative records and rules. Money remaining is manually entered in phase one; silver weight balances are posted separately for each legal company and customer/supplier direction.

The product includes login, missing business support screens, cancellation, API-key administration, reliable retries and domain history. External client intelligence, extraction, conversations, messaging and orchestration are outside its scope. Issuing or retrieving documents never completes delivery. An explicit client-receipt decision submitted through API or UI completes only the confirmed quantity.

## 2. Contacts and decisions

| Role | Known owner | Responsibility |
|---|---|---|
| Business owner/dealer | Dipen Mandalia | Business rules, advisory payment review, signed bill, acceptance |
| Product owner | Business owner until assigned | Priority and future business changes |
| Accountant | Person not supplied | Tally invoice and cancellation confirmation |
| API/access owner | Not assigned | API contracts, key issuance, expiry and revocation |
| Implementation/operations owner | Software factory; named owner pending | Build, verification, deployment and backups |

The accountant does not require an application account. The dealer records accountant outcomes and uploads supplied files through API or UI. Administrator creates/resets dealer accounts; all dealers have the same business access. API keys have all business operations by default; password/key/security administration requires operator login. No identities or contact details may be invented.

## 3. Background

Commercial agreements, supplier files, physical bars, payments and delivery messages need a shared operational record. A booking describes nominal quantity and price. A planned delivery unit is an intended subdivision. A bar is actual stock with its own identity and weight. Dated delivery portions select nominal booking quantity and can link physical bars when known. Original terms and lineage remain visible; remaining-to-fulfil subtracts confirmed nominal, cancelled outstanding and explicit offset quantities, while selectable quantity also excludes pending active portions. Keep each category distinct; offsets never imply physical receipt. A fulfilment split is distinct from a commercial rate-fixing split. Original Bookings, Remaining Bookings and Bar Details are views; a fixed physical table count is not a business requirement.

One silver peti is 30 kg nominally, while a physical bar may weigh more or less. The original booking quantity and rate remain intact. A shortage is entirely priced at a dealer-entered adjustment rate or entirely carried. Extra weight automatically consumes prior same-company, same-relationship credit before all excess is priced. Both customers and suppliers need this treatment, with separate obligations.

Tally remains the accounting system. Phase one records operational receipts/payments and manually supplied remaining amounts. It does not derive an accounting balance. Tally balance retrieval belongs to a later phase.

## 4. Objective and acceptance measures

Make daily work visible and recoverable while preventing duplicate allocations, duplicate completion and lost weight obligations. No measured baseline was supplied. These are proposed launch gates, not historical performance claims.

| Measure | Proposed launch gate | Evidence |
|---|---|---|
| Complete workflow | All agreed phase-one requirements and BRD AC 01–12 pass | Signed scenario results |
| Allocation integrity | Concurrent requests for one bar yield exactly one active allocation | Concurrency verification |
| Receipt integrity | Retries and date changes never add completion twice | Retry/date-boundary tests |
| Weight integrity | Customer/supplier examples reconcile; drafts do not affect posted balances | Reconciliation tests |
| Manual money fidelity | Remaining amount shows time/source and stays independent of receipt totals | UI/API acceptance |
| Mobile usability | Core workflow works at proposed 360 px width | Dealer walkthrough |
| API parity/recovery | Core domain scenario completes through an API key; interruption/retry creates no duplicate effect | Contract and recovery scenarios |
| Operational readiness | Access control and backup restoration verified | Deployment record |

Recovery policy is confirmed: automated database/document backups on the same Windows Server 2019 VPS only, seven-day retention, cleanup and last-success status. RPO 15 minutes/RTO 4 hours apply to failures retaining backup storage, with restoration demonstrated before handover; total VPS/storage loss is outside that claim. Response-time targets remain engineering measures.

The following business measures complement the integrity tests. They are proposed measures, with no measured baseline or approved numeric target. The dealer owns target acceptance; record the walkthrough date, sample, observed baseline and agreed target before claiming an improvement.

| Business outcome | Proposed measurement | Acceptance evidence |
|---|---|---|
| Faster booking entry | Time from complete trade inputs to a saved representative gold/silver booking, measured in the current process and working application | Dealer walkthrough with the same sample and recorded timings |
| Pending work is visible | Time to identify all pending fixings and intended collections in an agreed dated sample; compare the results with the source records | Dealer-reviewed completeness result and timings |
| Weight obligations reconcile | Reconcile opening kg plus effective movements to closing kg for an agreed company/relationship/date sample | Reconciliation with every difference explained and source-linked |

## 5. Users and operating situations

| Participant | Job | Access |
|---|---|---|
| Dealer | Trades, stock, settlement and receipt review | Multiple password accounts, same business access |
| Administrator | Create dealer accounts and reset passwords; controlled security administration | Protected password hash, in-app change and server-local reset utility without email |
| Authorized external API client | Submit structured dealer requests and retrieve business state/files | API key with all business operations by default; client implementation is external |
| Customer | Receive documents and confirm goods | External communication, no portal |
| Supplier | Supply documents and goods | External input, no portal |
| Accountant | Prepare/cancel Tally invoices | Files/outcomes via dealer, no role |
| Logistics provider | Act on DO and signed bill | External communication, no portal |

Most dealer interaction is expected through an external API client. The mobile-first UI supports direct operation during calls and review; desktop supports dense review and Excel paste. Either channel remains independently usable. No client-specific journey or conversational interface is part of this product.

## 6. Value propositions

- Distinct booked, selected and confirmed quantities prevent prepared collections appearing complete.
- Central reservation rules protect physical bars when API clients and the UI act together.
- Company-specific silver obligations remain visible through later pricing, corrections and automatic delivery-only credit use against extra weight.
- Documents retain delivery, company, logistics and version context, available through API and UI.
- Manual money observations reflect the dealer's knowledge without suggesting bank or accounting verification.

## 7. Solution

### 7.1 UX and end-to-end flows

The companion UX specification assigns screen IDs. Required destinations are login/recovery, overview/today, parties/contacts, bookings and detail, pending fixing, supplier intake review, stock, delivery allocation, silver settlement, money entry, documents, domain history and configuration including controlled API access. Provide administrator dealer-account creation/password reset and in-app password change; no public signup, configurable role hierarchy, communication center or client-specific workflow module is required. Screens support direct business operations; they do not impose UI-only steps on API clients.

Sale preparation through API or UI: select legal company → create original booking → fix pricing or split partial fixing → create dated nominal portion → reserve available bars → choose silver treatment or leave Not chosen with warning → record manual money information and advisory payment/allowance warnings → issue DO then pro forma → attach external signed bill when available (pending is advisory) → retrieve stored files. Distribution is external. A separate explicit client-receipt command confirms only the identified nominal portion and can precede complete bar details; missing details remain warnings. Chosen weight treatment posts only with confirmed receipt and known actual weight; later linking or treatment has no second nominal effect.

Purchase flow: create original purchase → create dated partial supplier request → receive supplier packing list and supplier-issued DO for the logistics provider → review structured lines and request/purchase links → retain incoming stock → explicitly confirm nominal received subset and assess actual availability → reconcile known bars and supplier difference → record operational payment/manual remaining. Example: 100 kg purchased, 50 kg requested and confirmed, 50 kg remains. Supplier files alone do not confirm receipt or availability. Purchasing uses an incoming flow without generating an outgoing sales DO. Nominal receipt may precede full bar detail; later reconciliation must not double-count it.

### 7.2 Functional requirements

P0 and the agreed P1 conveniences are required for complete phase-one acceptance; P0/P1 indicate implementation order, not permission to deliver a smaller release. P2 is future scope. Acceptance applies to both UI and API where relevant.

Complete agreed phase one must work and pass all acceptance before delivery. A disabled required capability, draft-only profile or smaller initial release does not satisfy this scope. Former G01–10 now identify resolved decisions and required implementation proof/configuration in 10. Exceptional edits affecting issued documents or confirmed delivery remain deferred to a later SOP; ordinary defined cancellation and offset editing are included.

#### FR-01 — Authentication and controlled access · P0 · BR 41

Provide password login/logout and session expiry for multiple dealer accounts created/reset by the administrator. All dealers have the same business access. Protect password hashes; support admin password change in-app and server-local reset utility that sets a new admin password without recovery email or plaintext credentials. All API keys have all business operations by default; key expiry is dealer-selected date or no expiry, with immediate revocation. Password/key/security administration requires operator login; no public registration.

Acceptance: unauthenticated visitors cannot read records or files; logout invalidates the session; expiry allows recovery of an unsent draft without duplicate submission; invalid login returns a generic clear error; revoked machine access cannot mutate records; secrets never appear in history/logs. Demonstrate account creation/reset, in-app admin change, local recovery, expiry/no-expiry and immediate key revocation.

#### FR-02 — Legal companies and recipients · P0 · BR 01–03

Maintain nickname groups, legal companies, customer/supplier relationships, contacts, recipient purposes and logistics providers. Every transaction resolves one counterparty legal company and relevant own issuing company. Support multiple own legal issuers with independent details and sequences. Each counterparty company requires a normalized country-code phone (+ and 7–15 digits); shared numbers are allowed and never merge identities.

Acceptance: a nickname with two companies requires explicit selection; contacts can have different trade/delivery preferences; contact changes do not rewrite prior issued document snapshots; deactivating a used company preserves history; a company can have both relationship directions without merging obligations.

#### FR-03 — Bookings and planned units · P0 · BR 04, 08, 12, 16

Create sales/purchases for gold/silver with company, original date/terms, metal, product, nominal quantity/unit, pricing method, input rates and note/reference. Keep original booking, dated fulfilment portions, planned units and physical stock distinct. Client buyback is a separate purchase at its agreed price. Explicit full/partial sale/buyback offset matches outstanding quantities only in the same legal company and metal, retains both prices, labels Closed by offset and leaves unmatched quantity open. Offset creates no physical delivery, stock or automatic money adjustment. Ordinary offset entries are directly editable with linked quantities recomputed; exceptional issued/confirmed edits await later SOP.

Acceptance: four silver petis yield 120 kg nominal and four planned rows without stock; 1 kg gold in 100 g units can yield ten editable-size rows. Preserve original 10 kg booking and its terms while 3 kg confirmed on 1 August and 3 kg on 3 August leave 4 kg. Every portion traces to its original reference. Rates show INR/10 g gold and INR/kg silver; reject nonpositive quantity/inconsistent subdivisions. Remaining is derived, not an independently editable duplicate booking. Planned rows create neither stock nor receipt.

#### FR-04 — Reference Rate fixing · P0 · BR 09–11

Allow premium/discount before Reference Rate fixing. Use Reference Rate throughout. Base rate equals confirmed Reference Rate plus signed premium. Partial fixing creates linked portions conserving quantity.

Acceptance: pending rate blocks DO/pro forma issue; fixing 60 kg of 120 kg yields fixed 60 kg plus pending 60 kg; different fixings retain their own rates; splitting cannot duplicate selected/delivered quantity. If existing links cannot be conserved, return a clear conflict requiring reconciliation. Outright fixed trades do not require another fixing.

#### FR-05 — Calculation profiles · P0 · BR 13–14

Show base, GST, applicable TDS and final value with explicit rate basis, effective settings and issued snapshots. Defaults are GST 3% and applicable TDS 0.1%. Outright sale and purchase base equals inclusive rate/(1+GST); first implementation excludes TDS on outright trades in both directions, with applicability configurable and accountant review retained. Non-outright applicable purchase TDS uses the corrected pre-GST basis; spot basis includes duty.

Acceptance: inclusive 103 at 3% gives base 100 per quoted unit; outright purchase and sale apply no TDS under the initial profile. Configuration changes preserve issued snapshots. Spot and Reference Rate plus premium apply to both sales and purchases. Spot/premium units are USD/troy oz; manual reusable editable FX and manual duty use workbook factors in 06. Final money rounds to whole INR, exact half toward zero, with separate round-off and full precision retained. Verify documented worked examples. Adjustment tax is external; do not add an unapproved business-policy gate.

#### FR-06 — Booking list, inline edit and paste · P0 core; P1 bulk convenience · BR 07, 20, 36

Provide search/filter/totals, expandable bookings, inline pencil edit and truck delivery selection. Bulk Excel paste has review and row errors.

Acceptance: edits do not create delivery; booked quantity cannot fall below confirmed delivery or invalidate commitments; stale edits show conflict/latest state; invalid paste rows are not silently saved; physical bar IDs/weights remain outside booking rows; phone actions do not depend on hover.

#### FR-07 — Supplier intake review · P0 · BR 05, 15, 17–19

Allow dated incoming partial requests against original purchase bookings before supplier files arrive. Retain supplier-issued DO and original Excel/PDF/image/text packing lists. Accept structured draft rows by API, manual entry or paste and link lines to purchase/request portions. Each intake has one logistics provider; mixed-metal lines may link different purchases. Commit only reviewed data; unstructured extraction is external.

Acceptance: original 100 kg purchase permits a 50 kg request with 50 kg not requested, then supplier DO/list linked to that request. Neither request nor file upload confirms receipt. Preserve requested, pending, confirmed and remaining history. Leading-zero IDs survive; repeated import/commit creates no duplicate stock; possible duplicate physical bars require review using supplier + refinery/brand + bar number. Dealer uses an existing bar or explicitly identifies a distinct physical bar and records the decision; cross-supplier/refinery serial matches are not automatically identical. Ambiguous purchase links need explicit choice; correctable drafts retain originals. API and UI use identical review rules.

#### FR-08 — Physical stock and availability · P0 · BR 05, 18–19

Track physical identity, metal, actual kg, source intake/purchase, logistics, optional brand/purity and state. Incoming is distinct from available for collection.

Acceptance: supplier DO alone never makes stock available; unavailable bars cannot be reserved; identity collisions require review; delivered stock is absent from available stock. One physical bar cannot be allocated twice. Suspected duplicates need the recorded dealer resolution, using existing or explicitly distinct physical identity.

#### FR-09 — Delivery selection · P0 · BR 04, 20, 37

Create dated nominal portions against sales bookings with original-booking/company/rate links and optional note. Prefill remaining selectable quantity. Preserve planned, confirmed and reversed history; this is fulfilment subdivision rather than another commercial agreement.

Acceptance: selecting two of four petis selects 60 kg without changing confirmed totals. Active pending selections plus confirmed quantity cannot exceed contracted quantity under concurrent requests. Remaining-to-fulfil subtracts confirmed nominal, cancelled outstanding and explicitly offset quantities; selectable additionally excludes pending selections. Display delivered, offset and cancelled separately; offsets never increase confirmed delivery. Original 10 kg with dated 3 kg and 3 kg confirmations displays 4 kg remaining. Removing eligible pre-issue selection restores selectability; date rollover never completes delivery.

#### FR-10 — Reservation and document grouping · P0 · BR 21–24

Reserve explicit available bars; reservations may precede payment. Keep optional oldest-eligible-booking selection separate from optional oldest-eligible-stock selection. Each preview names its ordering basis, uses stable tie-breakers and requires deliberate selection; explicit dealer choices prevail. Document groups contain one legal company and logistics provider and may include multiple booking rates.

Acceptance: concurrent allocation of one bar has one winner with actionable conflict for the loser; choosing oldest booking is not silently interpreted as choosing oldest stock. Unissued selections may be changed/removed without retained change history; original booking remains. Changing issued allocations requires cancellation. Reject mixed company/logistics issue. No fractional physical-bar allocation is introduced without an approved cutting process.

#### FR-11 — Manual operational money · P0 · BR 25–26

Record client receipts, supplier payments and manually entered signed remaining amounts per legal company/direction, time, source/reference and optional booking links. Payments do not change manual balances. Oldest-booking-first helps reference selection but creates no accounting ledger.

Acceptance: receipts never subtract automatically from remaining amount; company observations remain separately dated and corrected. For customer allowance comparison only, aggregate signed balances across companies under one nickname; missing company balance counts as zero. This aggregation does not imply bank verification or maintained accounting.

#### FR-12 — Advisory payment and customer allowance · P0 · BR 27

All payment controls are advisory. Show missing payment information and customer nickname allowance excess without blocking processing or separate approval. Customer nickname allowance defaults to INR 100000 and is dealer-editable. Compare with signed per-company manual balances aggregated under that nickname; suppliers have no customer allowance warning.

Acceptance: missing payment and an above-allowance customer proceed through issue/receipt without approval. Balances +150000 and −60000 aggregate to 90000; an absent company adds zero. Editing allowance changes the warning only. Supplier payments stay manual. Document/receipt status never proves bank payment.

#### FR-13 — Silver settlement draft · P0 · BR 28–30

Show nominal/known actual kg, directional difference, opening posted balance, eligible credit automatically used, credit remaining, all priced or all carried shortage, explicit adjustment rate, money direction, placement and projected closing kg. Separate CUSTOMER/SUPPLIER accounts per legal company. Treatment states include Not chosen, Carry, Priced, Credit applied, Weight pricing pending, No difference and Reversed.

Acceptance: customer 30 nominal/29 actual means we owe 1 kg; supplier 30/29 means supplier owes 1 kg. Product positive means party owes us; openings preserve direction in words. A current shortage of 1 kg is entirely priced or entirely carried; reject 0.4 priced/0.6 carried. Original rate and quantity stay unchanged. Unknown actual/treatment stays unresolved without invented postings. Automatically use credit owed to the party against extra weight, in the same legal company/relationship only. With old credit 1 kg, actual 30.5 on nominal 30 consumes 0.5 and leaves 0.5; actual 31.5 consumes 1 and prices 0.5. Supplier receipts mirror this. Current pro forma or separate later settlement are placement choices for both priced shortage and mandatory excess. Missing rate shows Weight pricing pending and permits processing. App records agreed adjustment amount; tax is handled externally in Tally. Money-handling instructions never mark payment or update manual balances.

#### FR-14 — Weight posting, application and reversal · P0 · BR 31–32

Drafts do not post balances. Post selected customer/supplier treatment only after explicit receipt and known actual weight. If receipt precedes choice or physical details, keep unresolved status, then post later treatment once without repeating nominal receipt. Support dated opening entries, append-only corrections/reversals and as-of balances. Price existing open carry fully or partially at an explicit agreed rate with allocations to source entries; reduce open kg once. Automatically apply available same-company, same-relationship credit against extra physical weight at delivery/receipt settlement only, without changing the next commercial booking. Serialize physical credit use with later source-entry pricing to prevent double consumption.

Acceptance: late carry/pricing produces one effect after nominal receipt already completed; later linking alone does not silently choose treatment. Price 0.4 kg of an existing 1 kg source entry leaving 0.6 kg open. Concurrent settlements cannot consume the same open kg twice; reversal surfaces dependencies. Opening/correction effective dates determine historical sums. Companies/nickname and customer/supplier accounts remain separate. Money-handling instructions never alter manual money remaining or imply paid. Keep normal document cancellation safeguards; exceptional edits affecting issued/confirmed records await the later SOP.

Pricing is bounded by both source-entry capacity and the same-sign current net account obligation after opposite movements. An account with +1 kg and −1 kg has no net outstanding weight to price; simultaneous pricing must not bypass that limit.

#### FR-15 — DO and pro forma · P0 · BR 06, 10, 24, 31, 38

Generate/store DO then pro forma PDFs using clean standard templates and frozen calculation data. Own-company details/logo are editable for new documents only. Give each own issuer independent DO and PF sequences per financial year, e.g. DO/2026-27/0001 and PF/2026-27/0001; cancelled numbers are never reused. Include legal company, logistics, delivery portion, bar IDs/weights, separate rate lines and selected priced adjustments where applicable; show unresolved treatment explicitly as a warning. Provide print and version status.

Acceptance: bar-specific issue needs complete necessary bar details, supported fixed pricing, valid grouping/allocation. Payment and signed-bill warnings require no separate approval. Not chosen weight treatment alone does not block DO issue or invent an adjustment. An explicit nominal receipt can exist before details are complete but cannot bypass bar-specific document requirements. Retry returns the same issued result; configuration changes preserve issued PDFs; represented settlement changes follow cancellation/reissue. The application does not create Tally tax invoices. Verify standard samples, issuer/FY sequence isolation, concurrent unique issue and cancelled-number nonreuse. Pending adjustment pricing is identified visibly and does not block processing or imply a settled amount.

#### FR-16 — External signed bill and file access · P0 · BR 06, 38; WF 05–06

Attach externally prepared Tally invoice and bill signed by Dipen Mandalia to the correct group. Retain metadata/uploader and discover files by party/date/delivery. Supersede incorrect attachment with history.

Acceptance: signed tax bill pending is advisory; processing continues and attachment can follow later; filename alone is not signature proof, and operator records assessment; failed upload does not appear attached; unauthorized users cannot retrieve files; cancelled/replaced versions remain clearly marked in history.

#### FR-17 — API-first domain access and retry parity · P0 · BR 02, 34–35, 39, 41; WF 02, 06

Expose all ordinary business queries and mutations through a documented versioned API authenticated by API keys with all business operations by default. This includes companies/contact preferences, bookings/fixing, calculations, files/intake review, stock, allocations, manual money, offsets, weight settlement, documents, receipt, cancellation and domain history. Return persisted business status, record versions, structured validation errors and authorized file references. API credential administration is a controlled operator function.

Acceptance: an API key can complete the ordinary sale and supplier domain scenarios without mandatory UI actions; UI edits appear in subsequent API reads; retrying a mutation with the same idempotency key returns its existing result; a stale version returns an actionable conflict; revoked keys lose access; secrets are not returned after initial credential issuance or recorded in history. No communication task, sending endpoint, inbox/outbox, external client workflow engine or external message reconciliation is required.

#### FR-18 — Explicit client receipt · P0 · BR 04, 34, 39; WF 07–08

Accept explicit client receipt for a specific original booking/delivery portion and confirmed nominal quantity or identified subset via API/UI, with source reference, confirmation business date/time and actor/credential provenance. Phone confirmation can be recorded with a note/reference. Unstructured interpretation remains external; proof-of-collection upload is not mandatory. Allow nominal-only receipt when bar links are incomplete and show a missing-detail warning.

Acceptance: attachment/read receipt/document issue/midnight never completes delivery. Partial receipt completes only confirmed nominal quantity. A 10 kg booking with two dated 3 kg confirmations leaves 4 kg. Duplicate references/retries and above-pending receipt are rejected or replayed safely. Later physical linking reconciles the original event without adding nominal completion again; no bar or actual weight is fabricated. Transactionally update nominal totals and known bar states; post only chosen treatment with known actual weight and otherwise retain unresolved warnings. Conflicting evidence requires correction.

Receipt evidence has a stable business identity independent of the API key, UI session or transport retry key. The same identified evidence and receipt scope returns its existing effect; conflicting changes are rejected. Distinct partial receipt events must be explicitly identifiable.

#### FR-19 — Supplier receipt · P0 · BR 15, 19, 28–32

Confirm incoming nominal subsets against purchase/request portions, with explicit source evidence and business date. Retain supplier DO, packing-list and logistics links. Receipt is separate from file import and from availability assessment, and never creates an outgoing sales delivery. Permit nominal-only incoming receipt with missing bar details visible for later reconciliation.

Acceptance: an original purchase of 100 kg, a request for 50 kg and explicit confirmation of 50 kg leave 50 kg open. Request/upload alone changes no confirmed quantity or supplier weight. Later bar linking does not repeat nominal receipt. Linked known bars and selected settlement update once; unknown weight or Not chosen remains a warning with no invented carry/money. Retrying receipt or treatment changes neither stock nor balance twice. Unexpected bars/weights need reviewed correction; no customer receipt is fabricated.

#### FR-20 — Cancellation and correction · P0 · BR 23, 32–33

Cancel outstanding booking quantity only, retaining original and confirmed history. Automatically unwind dependent pending delivery steps in reverse order before releasing selections/bars. Preserve issued cancelled documents with reason/time and replacement links. If Tally invoice exists, hold cancellation pending and bars reserved until operator records accountant cancellation. Cancellation creates no automatic financial adjustment. Unissued selections may be changed/removed without retained change history. Confirmed receipts stay protected; exceptional issued/confirmed edit SOP is deferred. External notifications are outside scope.

Acceptance: cancelling a DO with active invoice does not free bars; accountant confirmation gates eligible release; cancellation status/reason and replacement links remain queryable; cancelling a PDF never makes delivered goods available; retain protected receipt and weight history; ordinary offset editing recomputes linked quantities without stock/money effects. Physical return is never inferred. Exceptional issued/confirmed cases are not reopened in phase-one Q&A.

#### FR-21 — Dashboards and history · P0 · BR 36–38

Provide overview, today, gold/silver ledgers, pending Reference Rate, daily delivery and received/due. Separate sales/purchases and booked/selected/confirmed/pending. Open summaries default to remaining nominal quantity.

Acceptance: business-date view shows intended collections/outcomes for that date; company/logistics groups show rates, bars, actual weights, same-day receipts, dated manual amount left, advisory allowance/payment warnings, settlement, documents, delivery status and business validation blockers; mobile cards support all core actions; empty results are clear; weight and money totals remain distinct.

#### FR-22 — Business status and domain history · P0 · BR 34–35, 39–40

Record material action/version, actor type or API credential identity, source reference, time and reason. Expose current domain status, validation blockers and durable document job results. History describes business changes, not external client tasks or conversation steps.

Acceptance: fixing/material allocation/offset/issue/cancellation/confirmation/posting are traceable; draft, pending document job, failed document job and completed business operations are distinguishable; stale edit cannot overwrite newer data; replayed mutation has one effect; secrets stay out of audit history; an external client interruption does not erase successfully saved business records.

#### FR-23 — Configuration, dates and recovery · P0 · BR 13, 41

Use Asia/Kolkata business dates, UTC timestamps, supported formula profiles, approved templates and machine-access configuration. Provide clear errors, recoverable drafts and operational restoration guidance.

Acceptance: UTC-boundary events appear on correct Indian business date; filters do not use host timezone; external client unavailability leaves UI usable; retry cannot silently lose/duplicate work; backup restoration is demonstrated before live use. Verify multiple dealer account administration/local password reset and HTTPS/certificate renewal on Windows Server 2019. Same-VPS database/document backups retain seven days with cleanup/status; demonstrate RPO 15 minutes/RTO 4 hours only for failures retaining backup storage. No cloud service or separate backup destination is assumed. Enter fresh opening bookings, stock and money/silver balances manually with chosen effective dates (including past dates), entered-at and actor. No historical migration is included.

#### FR-24 — Later Tally balances · P2 · BR 26; future phases

Retain a future boundary for Tally retrieval with legal-company mapping, source/as-of time and reconciliation. Phase one shows manual observations and must not claim live connectivity. Automatic invoices/bank integration require separately approved scope.

### 7.3 Invariants and implementation dependencies

1. Authentication and company identity precede transactions.
2. Bookings and reviewed available stock precede valid allocations.
3. Active selections plus confirmed nominal, offset and cancelled quantities never exceed booking quantity. Each category remains distinct; actual kg never replaces nominal completion.
4. Fixed supported pricing, valid grouping and allocation precede document issue.
5. Missing payment and allowance excess are advisory; processing never requires a separate payment approval.
6. DO precedes pro forma; signed tax bill pending is advisory and attachment can follow.
7. Explicit receipt evidence precedes nominal completion. Chosen treatment and known actual weight precede weight/money adjustment posting; partial receipt may retain Not chosen or missing-detail warnings. Late linking/treatment never repeats nominal completion.
8. Issued allocation changes require cancellation; accountant confirmation gates release when invoice exists.
9. Money remaining is a manual observation; silver balance is a posted ledger.
10. Elapsed time, sending and read receipts never imply goods received or paid.

### 7.4 Confirmed decisions and implementation inputs

Q1–60 are the latest confirmed source; former G01–10 are resolved decisions with implementation proof/configuration in 10. Support multiple dealers/admin, full-business API keys, multiple own issuers, explicit partial editable offsets, advisory payments, customer nickname allowance, delivery-only credit use and the confirmed formula/rounding model. No smaller first release is selected.

Deployment inputs are actual issuer details/logo, named deployment/account administration, initial credentials and later domain/subdomain. Implement and demonstrate HTTPS renewal, same-VPS seven-day database/document backup and scoped recovery targets. Fresh manual backdated opening records replace historical migration. Configured GST/TDS are supplied editable defaults with historical snapshots, not legal assertions. Only exceptional edits affecting issued/confirmed records are intentionally deferred to later SOP. Requirements reconciliation itself does not prove a working implementation.

### Business alternatives and trade-offs

These comparisons explain the selected operating model; they are not claims of vendor capability tests, measured costs or previously recorded owner rejection.

| Approach | Fit and limitation against the confirmed requirements | Disposition |
|---|---|---|
| Continue spreadsheets with Tally | Preserves the familiar process, but the stated scattered records do not provide the shared API/UI transaction boundary needed to enforce one active allocation per physical bar and repeat-safe receipt/posting | Does not satisfy the confirmed authoritative operational-record requirement as described |
| Extend Tally as the operational application | Might reduce duplicate entry, but its ability to support the required stock/receipt/weight workflows and full generic API parity has not been demonstrated in the supplied evidence | Capability, integration effort and cost would need evidence; direct Tally integration is outside phase one |
| Dedicated operations application with manual accounting observations | Fits the confirmed shared operational record and API/UI rules while Tally retains accounting; requires separate entry and disciplined cutover/reconciliation | Selected product scope; implementation evidence and deployment costs remain to be recorded |

### Business risks and existing controls

| Risk | Existing control and acceptance evidence | Residual limitation or decision |
|---|---|---|
| Duplicate or wrong-company allocation | Explicit legal company, exclusive reservations and concurrent-request tests: FR-02/10 | Supplier/refinery/serial suspicion rule is confirmed; dealer records existing/distinct resolution |
| Misread payment warning | Advisory payment/allowance displays: FR-11/12 | Manual signed observations do not verify bank payment; they never introduce an approval block |
| Receipt completes while physical detail or weight treatment remains unresolved | Visible missing-detail/Not chosen status and late one-time reconciliation: FR-13/14/18/19 | Dealer uses the existing dashboard/history to find unresolved records; no invented shortage treatment or unsupported extra receipt gate; extra-weight credit use is automatic when eligible |
| Inaccurate manual money observation | Dated source, Unknown distinction and retained corrections: FR-11 | No accounting or bank reconciliation is implied |
| An obsolete document is used outside the application | Stored version/cancellation status and replacement links: FR-15/20 | The application cannot revoke downloaded external copies or verify their distribution; users must consult current stored status |
| Cutover loss or failed restoration | Fresh manual dated openings and demonstrated restoration: FR-23 | Same-VPS backups cannot protect against total VPS/storage loss; RPO/RTO apply only when backup storage survives |

The dealer must be able to find unresolved physical details and treatment from existing dated delivery/status views and follow each record to its source. An acceptable unresolved duration or escalation schedule has not been supplied and must not be invented. External messaging remains outside scope.

### 7.5 Acceptance traceability

| BRD acceptance | Product requirements | Demonstration |
|---|---|---|
| AC 01 | FR-03 | Four petis/120 kg/four planned rows |
| AC 02 | FR-04,05,15 | Pending issue block and conserved split |
| AC 03 | FR-03,06,09,18 | Original 10 kg / dated confirmations of 3 kg + 3 kg / remaining 4 kg; nominal-only receipt and later physical reconciliation |
| AC 04 | FR-08,10,22 | One concurrent reservation |
| AC 05 | FR-07,08,19 | Purchase 100 kg / request 50 kg / files / receipt 50 kg / remaining 50 kg; mixed-metal and retry |
| AC 06 | FR-13,14,18,19 | Not chosen/late treatment, source-linked carry pricing, dated opening/as-of and one-time directional posting |
| AC 07 | FR-11 | Manual remaining independent of receipts |
| AC 08 | FR-10,15 | Multi-rate group, mixed logistics rejected |
| AC 09 | FR-12,20 | Advisory payment, cancellation and offset rules |
| AC 10 | FR-15,17,18 | Document retrieval leaves receipt pending; explicit partial receipt and retry/date safety |
| AC 11 | FR-21 | Mobile/desktop daily view |
| AC 12 | FR-01,17,22,23 | UI/API shared state, safe retries and API-key revocation |

Required negative/recovery checks: stale edits, concurrent quantity over-selection, duplicate intake, identity collision, unavailable stock, issued allocation change, session expiry, revoked key, failed upload, PDF retry, unknown-payment warning without gate, invalid mixed current-shortage treatment versus allowed Not chosen, missing/conflicting receipt decision, nominal-only receipt and later linking, late treatment and concurrent source-carry pricing, dated opening/correction, pending accountant cancellation and interrupted API response after commit. Each failure exposes saved business state and an actionable error or retry result.

## 8. Release

Deliver the complete agreed phase one after implementation evidence passes; no promised calendar or smaller initial release is selected. Deployment configuration may be populated later without reopening resolved policy.

| Stage | Deliverable | Exit gate |
|---|---|---|
| A Foundations | Requirements, screens, data model, contracts, resolved decision traceability | Cross-document rule review |
| B Core slice | Login, parties, bookings/fixing, intake, stock, selection | Quantity/allocation invariants pass |
| C Delivery slice | Money warnings, offsets, weight, PDFs, bill, receipt, cancellation | Complete sale and supplier scenarios |
| D API parity/recovery | Full domain API, API-key controls, retry safety and history | API-only business paths, interruption and revocation scenarios pass |
| E Business acceptance | Mobile walkthrough, approved profiles/templates, restore drill | All agreed phase one and BRD AC 01–12 accepted |
| Later | Tally retrieval and separate integrations | New scope/reconciliation acceptance |

Complete agreed phase one, including specified convenience features, must work before delivery. Live release requires the concrete build, sample documents and passing business/API/recovery scenarios; an unimplemented or disabled required method does not satisfy acceptance.

Definition of done: working UI/API, durable storage, private files, manual opening/setup guide, sample data without secrets, invariant verification, recoverable operations and clear phase-two boundaries. Screens alone, successful compilation alone or mocked APIs alone do not satisfy this PRD.



---

# Screen specification and interaction contract

Version 1.4 · 7 November 2026 · Q&A decisions through Q60 govern production behaviour.

## Authority and selected design

Read documents 00, 01 and 02 and `references/handoff-qa-decisions.json`. Confirmed Q&A overrides contradictory mock behaviour. Preserve the approved seven-area navigation and nickname → legal company → booking tree. Selected visual authority is Emerald Treasury unified sage, documented in `design/emerald-reference/docs/REFERENCE-CONTRACT.md`: emerald navigation, gold actions, ivory canvas, serif titles, sage inline nested booking headers on every device, no side-detail pane. Phone/tablet use compact cards and five-item bottom navigation exposing all seven destinations; desktop retains comparison tables. The 16 supporting screens extend that design system; they have no accepted high-fidelity screenshot authority. Earlier Precision Ledger/Bullion Desk concepts and old React skins are historical references, not the selected visual contract. Generated board labels are illustrative, never exact production calculations. Package-local latest design references are linked by the package README.

The reference prototype and offline screen sample demonstrate session-only interactions, not authentication, API, durable storage, real documents or production acceptance. Contact revision in `design/emerald-reference/handoff/CONTACTS-REVISION.md` is authoritative for nickname grouping and required per-company international phone; Q60 governs conflicting business labels/forms.

## Shared behaviour

Administrator creates/resets multiple dealer accounts. All dealers have equal business access. Passwords are hashed; administrator can change password in-app and use a protected local reset utility. No recovery email or public signup. API keys have all business operations by default, chosen expiry or no expiry and immediate revocation; password/key/security administration requires login. Business actor and issuer identity remain explicit.

Seven primary areas: Overview, Today, Gold Ledger, Silver Ledger, Reference Rate Pending, Delivery Dashboard, Received & Due. Stock, Contacts, Activity and Settings support them. Global booking action remains available. Distinguish own issuing legal company from customer/supplier legal company. Each issuer has independent DO and PF financial-year sequences.

Use Asia/Kolkata business dates, explicit nominal/actual kg and gold INR/10 g versus silver INR/kg. Peti is 30 kg nominal. Spot quotes/premium are USD/troy ounce, premium added before INR conversion; manually entered USD/INR reuses editable last value. Duty is manually entered with explicit INR/10 g gold or INR/kg silver units. Full precision retained; final INR nearest whole rupee, exact half ties toward zero, separate round-off line. Weight adjustment tax is external Tally work.

Money is manual per company. Customer nickname allowance defaults 100000 INR and is editable; sum signed company balances, missing contributes 0. Missing still visibly differs from entered zero. Customer warning only, no supplier allowance. Payment/allowance warnings never block any processing or require separate approval. Signed bill pending also warns and permits continuation/attachment later.

Silver shortage: price entire shortage OR carry entire shortage, no partial split. Extra actual weight automatically consumes available carried credit in the same legal company AND relationship at delivery settlement only; remaining extra must be priced. Show consumed credit and remaining credit. Customer/supplier mirror; no cross-company/nickname/relationship consumption. Pending adjustment rate shows Weight pricing pending and incomplete amount while processing continues. Existing carry may also be priced later by agreement. Posting is once-only against known receipt scope; nominal completion is never repeated. Original booking rate/manual money stay unchanged.

All pages need loading/empty/error/retry/offline states, input retention, visible focus, labels/errors, keyboard access and touch controls at least 44 px. Verify 320/390/768/834/1024/1194/1440, 200% zoom, keyboard-open forms, portrait/landscape; no page horizontal overflow. Server success precedes final success status. Idempotent retry/version conflicts protect business writes. Dialog focus restores on close.

## 23 production screen contracts

| ID | Screen and actions | Required states/validation and responsive mapping |
|---|---|---|
| SCR-01 | Password login for admin/dealers | Generic errors/throttling/session expiry; equal dealer access; centered phone form |
| SCR-02 | Admin password reset/help | Admin resets dealers; protected local utility resets admin hash; no email; confirm new password; no readable stored password |
| SCR-03 | Overview, issuer/company filters, create booking | Remaining, selected, confirmed, cancelled outstanding and closed-by-offset separately; stacked summaries |
| SCR-04 | Today, business date, sales/purchases/money | Date never confirms delivery; manual money once per entry; chronological phone cards |
| SCR-05 | Gold Ledger, root bookings/dated portions, edit/cancel/offset/select | Preserve original prices/history; offset distinct from received; nested sage cards/table |
| SCR-06 | Silver Ledger, nominal peti/kg, actual, CUSTOMER/SUPPLIER credit | Separate legal-company/relationship obligations and consumed/remaining credit; explicit directions |
| SCR-07 | Booking create/edit, own issuer, party, direction, metal, method/rates/FX/duty | Spot/Reference Rate/outright; positive nominal; explicit units; protected issued/confirmed edits defer exceptional SOP; ordinary editable terms retain provenance |
| SCR-08 | Inline dated delivery selection, edit/remove | Quantity within available; selection not receipt; unissued selection change/removal has no user-facing change history; original booking preserved; unwind pending steps first |
| SCR-09 | Pending Reference Rate, partial fixing | Conserved root lineage; fixed/pending separate; unsupported price inputs never fabricated; inline mobile form |
| SCR-10 | Delivery dashboard by date, issuer, party/logistics | Allocation/settlement/payment warnings/documents/receipt distinct; pending signed bill allows continuation; phone nested groups |
| SCR-11 | Bars, planned units, actual weights, optional reviewed FIFO | Leading-zero serials; stock eligibility/concurrent claims; supplier+brand/refinery+serial duplicate suspicion reviewed; same bar never allocated twice |
| SCR-12 | Supplier intake review: upload/paste/manual rows | Preserve attachments; mixed metal with correct purchase links; duplicate dealer chooses existing or distinct physical bar with decision; files alone not stock receipt |
| SCR-13 | Purchase requested portions and explicit receipts | 100 purchase/request 50/received 50 leaves 50; request precedes files; nominal-only allowed with warning; supplier mirror settlement; never outgoing sales DO |
| SCR-14 | Delivery weight settlement | Shortage price-all/carry-all; extra auto credit absorption then mandatory excess pricing; rate pending warns/continue; current PF or later placement; no app adjustment tax; mobile directional summary |
| SCR-15 | Dated opening/correction, credit usage/history, later agreed pricing | Same company/relationship, source linkage, no double consumption; physical credit use included now at settlement; no future-use policy gate |
| SCR-16 | Manual receipts/payments and dated manual remaining | Independent amounts; signed nickname customer aggregate, missing 0; editable 100000 default allowance; no automatic reduction; dated history |
| SCR-17 | Advisory customer allowance/payment review | Show component balances, missing entries, net signed total/limit and warning; supplier has no allowance; no approval action or processing block |
| SCR-18 | DO→PF, own issuer details/logo/FY sequence, stored PDFs, signed bill | Fixed bar-specific pricing/allocation requirements; signed-bill-pending and adjustment-rate-pending warnings allow continuation; unfixed commercial Reference Rate still blocks rate-dependent issue; issuer-specific nonreused numbers; new settings affect new snapshots only |
| SCR-19 | Cancellation/outstanding booking and document scope | Unwind dependent pending steps in reverse; invoice cancellation awaits operator-recorded accountant confirmation before releasing bars; preserve issued/cancelled history; confirmed scope protected; extraordinary edit SOP deferred |
| SCR-20 | Explicit receipt and later physical reconciliation | Identified nominal scope, date/evidence; no midnight/read-tick completion; whole known bars; unknown physical warning; later link no second nominal; atomic posting/retry |
| SCR-21 | Nickname→legal companies→contacts; customer allowance | Inline expandable nickname counts; add company prefills nickname; phone required plus-country-code 7–15 digits/nonzero first, shared phone allowed; legal identity never merged by phone; no messaging integration |
| SCR-22 | Business history, actor, issuer/company, linked versions | Booking cancellation/offset edits/documents/receipt/weight provenance retained; unissued selection edits/removal not exposed as user-facing history; no secrets |
| SCR-23 | Admin/dealer accounts/reset, own issuers/logo, taxes, keys, backup | Equal dealer business access; ADMIN-session security/settings administration; show-once key; expiry/no-expiry/revoke; per-issuer FY sequences; Windows Server 2019 HTTPS/domain later; local seven-day backup status |

## Source-area mapping and production flows

| Seven-area source | Main production screen | Supporting screens |
|---|---|---|
| Overview | SCR-03 | 01–02,07,21–23 |
| Today | SCR-04 | 13,16,20,22 |
| Gold Ledger | SCR-05 | 07–09,11,19–20 |
| Silver Ledger | SCR-06 | 07–09,13–15,19–20 |
| Reference Rate Pending | SCR-09 | 05–07 |
| Delivery Dashboard | SCR-10 | 08,11–14,17–20 |
| Received & Due | SCR-16 | 17,21–22 |

Sale: original booking→dated selection→allocation→weight treatment/advisory money→DO/PF→optional later signed bill→explicit receipt. Nominal-only receipt may precede physical details; reconcile once. Supplier: original purchase→requested portion→files/intake→explicit receipt/settlement. Booking cancellation affects outstanding only, automatically unwinds pending dependencies, preserves confirmed history and never adjusts money. A genuine buyback is a separate purchase at its agreed price. Explicit full/partial offset links same-party-company/metal SALE+buyback outstanding quantities, labels Closed by offset, preserves both prices, creates no physical/stock/receipt/money effects. Edit offset directly with version/provenance; unmatched quantity remains open. Unissued selection removal needs no user-facing history. Extraordinary issued/confirmed edits are deferred SOP, not a reason to reopen settled ordinary policies.

## Opening and deployment surfaces

Start fresh through manual opening bookings, stock, money and CUSTOMER/SUPPLIER silver balances with chosen effective dates (including past), separate entered-at and actor. Historical spreadsheet migration is excluded. Windows Server 2019 user-owned VPS, HTTPS domain supplied later; do not block software completion awaiting domain value. Automated database/document backup stays on same VPS, retention 7 days, cleanup and last-success status. RPO 15 minutes/RTO 4 hours are targets only for recoverable failures with intact local backups; total VPS/storage loss is outside this recovery claim. Demonstrate restore before handover and disclose costs. Completed Q&A business choices need implementation/configuration acceptance, not repeated policy approval.






---

# High-level design

Status: proposed implementation design v1.4, 7 November 2026. Final Q1–Q60 in references/handoff-qa-decisions.json supersede older business behavior. This document describes software to build, not deployed software.

## Application and authority

Use one TypeScript modular monolith, responsive web UI, REST API, background worker and PostgreSQL. All clients invoke the same application services. The administrator creates multiple dealer accounts; dealers have equal business access. API keys grant all ordinary business operations by default, with optional expiry and immediate revocation. Passwords, users, key/security administration and settings require an ADMIN session; no API key can administer them. No public registration, customer portal, message sending, extraction engine, bank connection or live Tally connection is included.

The complete agreed phase one must work before handover. Engineering kickoff records supported Windows Server 2019-compatible framework/runtime/library versions, exact repository layout, migration owner and commands. The implementation agent must verify compatibility and supported versions then; this package does not pick unverified versions.

| Component | Responsibility |
|---|---|
| Identity/admin | ADMIN and DEALER accounts, hashed passwords/sessions/API keys, local admin reset, settings |
| Parties | Nickname → legal companies → contacts; required company trade-confirmation phone, shared numbers permitted |
| Own issuers | Multiple own legal companies, business details/logo and independent FY DO/PF counters |
| Trading | SALE/PURCHASE bookings, Reference/Outright/Spot, planned units, fixing lineage, cancellation and explicit offsets |
| Stock | Supplier requests/files/review, received and available facts, identity review and whole bars |
| Delivery | Dated selections, reservations, explicit nominal/physical receipt and reconciliation |
| Silver | Company+relationship accounts, shortage choice, automatic excess credit absorption, later carry pricing |
| Money | Independent manual payments/balances, signed nickname advisory allowance |
| Documents | Frozen DO/PF snapshots, worker jobs, private PDFs and later external signed bill |
| Operations | Audit, recovery, private local files and same-VPS backups/status |

## Deployment and recovery

Deploy on the user's dedicated Windows Server 2019 VPS with IIS HTTPS reverse proxy, application/API service, worker service and PostgreSQL. Domain/subdomain is supplied later as deployment configuration. Configure a certificate and monitored automatic renewal. Runtime services use separate least-privilege local identities; store secrets outside source and web roots. Persist documents/uploads in a private local filesystem directory outside IIS public roots. Download through authorized API streaming or expiring application grants; never expose permanent public filesystem URLs. No S3 or managed-cloud database is assumed.

Back up database and private documents automatically to a protected directory on the same VPS. Keep seven days, clean older backups automatically, and display last successful backup/error. Coordinate database recovery points, document manifests/checksums and durable job/evidence identities. Target RPO15 minutes/RTO4 hours applies only to recoverable same-server failure where that backup storage survives. A total VPS/storage loss can destroy live data and backups; this setup makes no recovery guarantee for that event. No separate backup destination is authorized. Rehearse supported recovery before handover and disclose costs. Production/test use separate databases/private directories/credentials; use synthetic test data.

## Commercial and physical separation

Each trade, supplier request/intake, delivery, stock/account record and document has an authoritative ownCompanyId. Nested commands derive and verify that context; reject mixed issuers in one group. A counterparty nickname contains distinct legal companies; shared phones do not merge companies or contacts. Company tradeConfirmationPhone is international + followed by 7–15 digits and is mandatory contact metadata, not a sending feature.

Booking records original commercial agreement and effective quantity. Planned units describe nominal denominations; bars describe actual stock. Keep original immutable creation snapshots, rate-fixing lineage and dated fulfilment portions. Remaining nominal = effective contracted quantity − signed confirmed nominal − explicit offset closure − cancelled outstanding quantity. Quantity available for selection also excludes outstanding selections/requests. Superseded fixing parents do not count twice. Actual kg never replaces nominal fulfilment.

Booking cancellation preserves original/confirmed history and affects outstanding quantity only. Before releasing unconfirmed selections/bars, unwind dependent steps in reverse order: accountant tax-invoice cancellation confirmation when applicable, dependent PF/DO cancellation, then reservation/selection release. Issued files/numbers remain historical. Unissued selection changes/removal need no user-facing change history. Confirmed receipts remain protected; exceptional issued/confirmed editing rules are deferred to the later SOP, not replaced by an invented mandatory reversal workflow.

A buyback is a separate PURCHASE at its agreed price. Explicit full/partial SALE–buyback offsets require same issuer, counterparty legal company and metal. Retain both prices/trades, label matched quantity Closed by offset, and leave unmatched scope open. An ordinary offset is directly editable under both booking locks. Offsets create no physical receipt, stock movement, weight movement or automatic money adjustment.

## Receipt and concurrency invariants

Receipt is an explicit identifiable event; attachment arrival, document issue, elapsed time and read/sent status never complete goods. Nominal-only receipt can precede physical details; keep actual weight unknown and visible warnings. Supplier nominal receipt identifies its requested portion. Optional typed sales delivery/selection shares identify a dated selected scope. Later physical reconciliation binds whole bars to the original nominal event and creates zero additional nominal effect.

Every mutation except authentication uses principal/operation Idempotency-Key with canonical request hash and persisted response. Permanent receipt evidence identity is independent of principal, route and retry key. Include issuer/company/direction and stable normalized confirmation/evidence scope; replay same canonical payload, conflict changed payload. Validate structured evidence, not inferred text. No confirmed bar can be received/reconciled twice.

Lock evidence claims first, then bookings, supplier portions, deliveries, receipt scopes, units/selections, bars, weight accounts and documents in deterministic UUID order. Revalidate current versions and all cross-record issuer/company/metal/logistics/quantity invariants under locks. Active-bar and active-selection uniqueness plus booking locks prevent duplicate claims and over-selection. Optimistic versions reject stale updates. Atomic business/evidence/weight/audit/job/replay commit precedes responses; no network/render calls inside transactions. Retry deadlocks boundedly with original identity.

## Silver settlement

Keep separate accounts by issuer, counterparty legal company and CUSTOMER/SUPPLIER. Positive signed kg means party owes us; negative means we owe party. Customer difference=actual−nominal; supplier difference=nominal−actual. Physical shortage is either PRICE_ALL or CARRY_ALL, never partly priced/partly carried. NOT_CHOSEN warns pending a shortage choice; receipt/processing can continue without fabricated postings.

Extra physical weight automatically absorbs available carried credit in the same company/relationship account before pricing the remainder. Customer old credit−1kg plus nominal30/actual30.5 consumes0.5 and leaves−0.5, no adjustment. Actual31.5 consumes1 and mandates pricing0.5. Supplier behavior mirrors this: earlier short receipt creates positive supplier obligation and later extra receipt consumes it. No cross-company, cross-relationship or cross-issuer consumption. Deterministic source allocations and account locks prevent repeated/concurrent consumption.

Dealer enters adjustment rate separately from original trade rate. A missing rate yields Weight pricing pending and an unresolved amount, never a processing block or invented zero. Place priced shortage or excess remainder on current pro forma or a separate later settlement. Record agreed adjustment only; its tax is handled externally in Tally. Full/partial later pricing of existing carry remains supported with explicit source allocations, capped by source capacity and same-direction net account balance. These rules are enabled phase one; there is no unresolved physical-application gate.

## Manual money and advisory readiness

Payments do not recalculate manually entered company balances. For customer nickname allowance, net signed company observations (DUE positive, CREDIT negative, SETTLED zero) under that nickname; missing balance contributes zero while remaining visibly missing on its company record. Default allowance INR100000 is editable per nickname. Warning is advisory; suppliers have no allowance warning. Missing payment, allowance excess or signed bill pending never requires an approval step and never blocks processing. Business validation still protects fixed price, grouping, physical scope and immutable document references.

## Pricing and documents

Reference Rate plus signed premium/discount and Spot are available for SALE/PURCHASE, GOLD/SILVER. Spot quote and premium are USD/troy ounce, premium added before conversion. Dealer enters USD/INR and duty per trade; last-entered FX is reusable/editable. Duty units are INR/10g gold and INR/kg silver. Preserve workbook constants32.12 and5000/155.5174 rather than silently substituting textbook constants. Trade GST/TDS settings start from supplied specification and remain versioned/configurable; first outright sale/purchase TDS is off.

Keep full Decimal precision through the whole calculation. Round final money to nearest whole INR, exact half ties toward zero; show round-off separately. No premature per-line rounding. Adjustment tax remains external.

DO precedes PF of the same frozen allocation scope. Transactionally reserve independent issuer+financial-year+kind numbers and allocation locks before rendering. Format DO/2026-27/0001 and PF/2026-27/0001; repeated text across different issuers is permitted by issuer-scoped uniqueness. Never reuse cancelled numbers. Snapshots retain issuer/client/logistics details, logo/template, input rates/taxes, exact/unrounded/rounded values, bar weights, credit usage, pending adjustment status, placement and source versions. Settings changes affect new documents only. Worker renders only saved snapshot and uses same job/number across crash retries; failed/cancelled jobs cannot unlock other live document scopes. Cancelled/replaced originals remain retrievable with linkage/checksums. External Tally invoice/signed bill may be attached later with advisory pending status.

## Opening and operational verification

Start fresh; no historical spreadsheet migration. Dealers manually enter backdated opening bookings, stock and company balances, retaining effective date separately from server enteredAt/actor. Opening silver states who owes whom with optional note. Historical queries use effective dates and optionally knowledge cutoff; do not present today's balance as a past observation.

Before handover demonstrate complete sale/purchase/API/UI scenarios, concurrency, retry/restart, multi-dealer/admin boundaries, issuer numbering, manual/advisory money, new silver examples, backdated openings, cancellation ordering and same-server restore. Initial latency targets remain proposed: ordinary interactions p95<2s at10 concurrent clients with50000 bookings/100000 bars, PDF≤30s for200 lines. Validate on the actual Windows VPS; no performance result is claimed here.


---

# Low-level design and implementation contracts

Status: proposed build specification v1.4. Authority:00/01/02 and final Q1–Q60 in references/handoff-qa-decisions.json. This package does not contain a production API, executed SQL migrations or tested deployment. Use generated contracts as reference, and freeze exact execution paths/versions at kickoff.

## Contract artifacts and conventions

contracts/build_contracts.py generates OpenAPI3.1, schema.sql and entity-dictionary.md from shared definitions. contracts/validate_contracts.py verifies structural references and final-Q&A regressions; it does not execute PostgreSQL or transactions. Current counts are reported by the generator/validator, not inferred from old versions.

UUID identity, positive integer versions, snake_case SQL/camelCase JSON, UTC instants, Asia/Kolkata business dates, decimal strings and arbitrary-precision Decimal arithmetic. Kg NUMERIC(18,6), entered input rate NUMERIC(24,8), money final amounts whole INR retained with full calculation inputs/unrounded results in typed snapshots. Reject excess scales/ranges, never silently truncate. businessDate/effectiveDate may be past; createdAt/actor are server-supplied.

## Accounts, authentication and administration

operator_account has ADMIN or DEALER kind; multiple DEALER accounts have identical business access. ADMIN creates dealers/resets their passwords and administers settings, own-company details, keys and security. All authenticated dealers can perform ordinary business operations; no configurable business-role editor. Provision the first admin through protected deployment setup. Passwords, server sessions and API keys are stored as strong one-way hashes, never readable credentials. Use a maintained password component with memory-hard hash parameters verified at kickoff, generic login errors and identifier/IP throttling. Secure HttpOnly SameSite cookies, CSRF on cookie mutations, idle/absolute expiry, logout revocation and server-side authorization are mandatory.

ADMIN may change its own password in-app after verifying current password. A local server-only reset utility, restricted by Windows ACL and local administrative authority, accepts a newly entered secret, updates the admin hash atomically and revokes affected sessions. The protected server file stores configuration/hash reference, never a readable password or public reset token. No recovery email/provider or unauthenticated password-reset route. Administrator dealer resets revoke target sessions and are audited without secrets.

API keys grant ALL_BUSINESS by default; dealer chooses expiry or no expiry, plaintext shown once, stored hash, immediate revocation/last-used metadata. Keys cannot manage users/passwords/keys/settings. OpenAPI marks ordinary operations x-api-key-business-access=ALL_BUSINESS and administrative ones x-operator-admin-required=true plus operator session security. ADMIN checks occur server-side. Domain history excludes sensitive security events. Every referenced resource must still match authoritative issuer/company/type and authorization; a broad business key does not bypass invariants.

## Issuers, parties and numbering

own_company holds each own issuer's legal name/address/tax ID/logo/settings version. party_group → legal_company → contact models customer/supplier nickname hierarchy. legal_company.trade_confirmation_phone is required: + then7–15 digits, no spaces; sharing it across companies/contacts is allowed, with no uniqueness constraint. Contact preferences are metadata, not message-sending workflows.

ownCompanyId is mandatory on authoritative booking, supplier portion/intake, physical bar, delivery, weight account, payment/money observation, document and offset records. Nested operations derive issuer from parent and reject a mismatching supplied issuer. One delivery/document cannot mix issuers. Account uniqueness=(own issuer, counterparty company, relationship); companies remain distinct beneath nickname. Identifier duplicate suspicion=(supplier company, refinery/brand, original bar number). Preserve leading zeros/case; normalized search keys never justify silent identity merge. Dealer records reuse-existing versus explicit-distinct resolution; active physical bar allocation uniqueness still applies.

Lock document_sequence(ownCompanyId,kind,financialYear) to increment atomically. India FY begins1April; derive from document business date. DO and PF have independent counters per issuer/FY; examples DO/2026-27/0001 and PF/2026-27/0001. UNIQUE(issuer,kind,FY,sequence) and UNIQUE(issuer,document_number); no global number-text uniqueness. Numbers reserved at request survive failed/cancelled rendering and are never reused.

## Booking, units, portions, offsets and cancellation

booking retains immutable original_nominal_kg/original_business_date/original_terms_json plus current effective commercial fields/version. RATE fixing creates conserved linked children and SUPERSEDED parent where partial; reporting excludes superseded parent quantity. planned_unit is nominal denomination independent of stock; split an unlocked unit into conserved lineage children rather than overwriting referenced quantity. Normal bar allocations are whole physical bars, never arbitrary fragments.

Remaining nominal = effective booked − signed receipt nominal − active explicit offset kg − cancelled outstanding kg. Outstanding selections/requests reduce selectable capacity separately. Under booking lock, validate confirmed+offset+cancelled+outstanding+new≤effective quantity. Count signed originals and corrections, regardless of is_effective metadata. Selected confirmed shares come from allocation receipt items OR receipt_item_selection shares; never both for one effect. Unselected nominal receipts never reduce an unrelated selection.

Supplier requested portions precede files; PURCHASE portion capacity includes already received and outstanding requested nominal. Reviewed intake lines link same issuer/supplier/metal/portion and one logistics provider. Committing intake creates PENDING bars only. Explicit supplier receipt and collection confirmation establish available stock; files alone do not. Manual opening_stock provides a separate physical-bar origin; exactly one intake_line_id/opening_stock_id is set.

TradeOffsetInput explicitly links an undelivered SALE and agreed buyback PURCHASE of same issuer/legal company/metal. Positive nominalKg≤both free outstanding quantities. Lock both bookings in UUID order, subtract prior offset before validating direct edit, atomically update offset and derived closure. Keep original rates and labels Closed by offset; unmatched remainder stays open. No receipt/stock/weight/payment effect. Ordinary offset edits are supported; exceptional edits affecting issued/confirmed scope are deferred to later SOP.

Booking cancellation only closes outstanding quantity and retains original/confirmed history. Unwind dependent unconfirmed workflow in reverse order. If external Tally invoice exists, keep cancellation pending and reservations held until authenticated operator records accountant cancellation reference/time; then cancel dependent PF before DO, release eligible allocations, remove selection. All referencing document locks must be cleared; confirmed scope remains protected. Unissued selection delete/edit requires no user-facing change history; preserve original booking and material issued/receipt records. No automatic cancellation money adjustment or negative sale. No public confirmed-receipt correction/reversal command is specified for the deferred SOP; stored historical reversal metadata is reserved for reviewed internal compatibility, not an invented phase-one editing flow.

## Transaction envelope and permanent evidence

1. Authenticate/session-or-key authorize, CSRF-check cookies, validate typed inputs and required Idempotency-Key except authentication. Serialize principal+operation+key; canonical request hash and persisted result replay identical requests and reject changed payload409.
2. Claim permanent receipt evidence before effects. Then global row lock order: bookings sorted UUID → supplier portions → deliveries → receipt/items → units/selections → bars → accounts → documents, each sorted UUID; sequence rows acquired consistently after scope locks. Discover IDs first, revalidate under locks. Workers use same order.
3. Compare quoted If-Match version after locking; stale409 carries current version. Check authoritative issuer/company/metal/logistics, stock, nominal and source-consumption constraints. Unique active bar/selection indexes supplement booking entitlement locks.
4. Commit business effects, evidence, audit, internal jobs and response replay in one transaction. No file scan/render/network in transaction. Bounded whole-transaction deadlock/serialization retries retain original identity; exhausted503 RETRYABLE_BUSY. A timeout retry uses original key.

Every receipt requires confirmationReference/evidenceScopeReference for an explicit identifiable event/scope; normalize NFC and boundary whitespace only, preserving case/zeros/internal characters. Derive issuer/company/SALE-PURCHASE from authoritative scope. evidence_key uses canonical tuple(issuer,company,direction,normalized confirmationReference,validated evidenceScopeReference). Unique evidence identity is independent of principal, transport key and route. Canonical evidence_payload_hash includes business scope/quantities, typed selection shares, received/business dates and evidence record, excludes transport/provenance secrets. Same evidence/hash returns original; differing hash409 RECEIPT_EVIDENCE_CONFLICT. Distinct partial confirmations need distinct evidenced event/portion IDs, not random retries. Phone receipt gets one stable operator record; do not infer identity from unstructured text. Supplier/file-hash import deduplication and receipt/movement/job uniqueness persist beyond HTTP replay expiry.

## Explicit nominal receipt and physical reconciliation

POST /bookings/{id}/nominal-receipts requires positive unconfirmed nominal scope, explicit evidence, receivedAt/businessDate. Purchase requires supplierPortionId. SALE may supply deliveryId plus nonempty selectionScopes[{selectionId,nominalKg}]; require both together, same booking/company/delivery/issuer, shares sum to receipt nominal and stay within unconfirmed selection capacity. Persist receipt_item_selection mappings and return ReceiptItem.selectionScopes. Without selected scope, permit clearly unselected booking-level nominal receipt; reject ambiguous overlap. No mandatory bar or DO prerequisite. Write actualKg=NULL and missing-physical warning; do not fabricate bars/weight effects.

POST /receipts/{id}/physical-reconciliations links original nominal-only receipt item to whole allocation/intake-line scopes under booking/receipt/bar/account locks. Customer barId+plannedUnitId may atomically create selection/allocation against already-accounted nominal scope; it is mutually exclusive with allocationId. Preserve typed selected-portion relationship, company/issuer/metal/logistics and total reconciled nominal≤unreversed original item. Insert no new signed nominal effect; prevent ordinary positive receipt of an already reconciled physical source and vice versa using cross-table authoritative checks under locks. Physical source links remain historical. Unreconciled portion remains visibly unresolved.

Physical customer receipt confirms identified allocations, sets bar DELIVERED and signed nominal effect once. Supplier receipt confirms intake scopes/purchase/portion capacity; receivedAt and separate collection fact govern availability. Partial receipt affects only selected whole scopes. Receipt never depends on payment, bill, elapsed time or messaging status. Late silver treatment/reconciliation posts chosen/automatic effects against existing source identity and never increments nominal again.

## Silver settlement and source consumption

Account signed convention: positive party owes us, negative we owe party. Customer d=actual−nominal; supplier d=nominal−actual. Customer physical shortage has d<0; supplier shortage d>0. For shortage, dealer chooses PRICE_ALL or CARRY_ALL; no partial price/carry partition. NOT_CHOSEN is valid pending treatment with warnings and no fabricated monetary/carry effect. Source remains actionable.

Physical excess: customer d>0, supplier d<0. Under account/source locks automatically absorb same-company/issuer/relationship opposite-sign carried credit up to excess magnitude. Select unconsumed posted credit sources deterministically by business_date,created_at,id; no cross-company/relationship netting. source net capacity must reflect prior pricing/applications; opposite-sign account net limits usable credit. Persist weight_application rows linking settlement/source/result movement. Customer absorption posts positive kg against earlier negative credit; supplier posts negative kg against earlier positive supplier obligation. creditUsedKg is magnitude; creditEffectSignedKg has sign(d). Mandatory remainder is priced with sign(d), no new excess carry.

Conservation: differenceKg = pricedKg + carriedKg + creditEffectSignedKg. Shortage has creditUsedKg0 and either all priced or all carried. Excess has carriedKg0, credit magnitude capped by excess/eligible source, priced remainder=remaining excess. Recheck source and net capacities under account lock and unique settlement/source effects. Customer credit−1,30/30.5→usage0.5,remaining−0.5,priced0;30/31.5→usage1,priced0.5. Supplier mirrored examples must pass. Group preview simulates deterministic scope order; at partial receipt commit only confirmed scopes, recompute their available credit under lock and retain issued represented snapshot. Do not consume the whole group for one bar.

Dealer rate is independent of booking rate. Missing adjustmentRate permits pricingPending=true, amount NULL and Weight pricing pending warning. Never use zero as unknown. POST /settlements/{id}/postings handles matching already-received/reconciled source once; later rate resolution records the pending agreed amount without repeating carry absorption or nominal receipt. Protect already issued representation; exceptional issued/confirmed edits are deferred to SOP rather than freely mutating historical snapshots.

Priced shortage/excess placement=CURRENT_PRO_FORMA or LATER_SETTLEMENT. Tax handling=EXTERNAL_TALLY; app records agreed weight adjustment, no adjustment tax calculation or money ledger. Later carry pricing remains full/partial at confirmed rate against explicit same-sign source entries; cap by both remaining source kg and same-direction net posted balance, reject zero-net/opposite-sign overconsumption, atomically append opposite PRICE_SETTLEMENT movement and source allocations. Automatic absorption and later pricing serialize on the same account. Effective-dated opening silver records who owes whom, actor/note. Posted physical/evidence/weight histories remain immutable except controlled supersession metadata; no consumer-visible arbitrary state PATCH.

## Manual money and advisory allowance

Record independent positive payment observations and independent manually entered company balances. DUE→positive signed amount, CREDIT→negative, SETTLED→0, UNKNOWN→null. Payments/invoices/offsets/weight adjustments never update these balances automatically. Customer nickname signed aggregate uses latest company observation as of selected business-day end; missing/UNKNOWN contributes0 for allowance but retains company missing label. Sum signed company records within nickname; allowance defaults100000 INR and is editable. Supplier accounts have no allowance warning. Existing company/account records remain separate.

ReleaseReadiness reports canProceed, true business blockingReasons and advisory warnings. Payment missing, above-allowance balance and signed bill pending are warnings only; no release-approval table, scope or API. Fixed valid pricing, complete bar-specific scope and correct document order are still business guards. Daily cash aggregates once per payment.id before booking joins; use half-open Asia/Kolkata day translated to UTC. Historical balances use asOf≤cutoff and optional createdAt knowledge cutoff; backdated entry does not fabricate prior knowledge.

## Trade calculation, rounding and snapshots

Reference base=Reference Rate+signed premium. Gold rateUnits=kg×100, silver=kg. Spot quote/premium units USD_TROY_OUNCE for both directions/metals. Add premium before conversion. Gold spot base per10g=(spot+premium)×32.12×USDINR/100+dutyINRper10g. Silver perkg=(spot+premium)×5000×USDINR/155.5174+dutyINRperkg. Preserve workbook constants as versioned profile inputs. FX/duty manual; reusable editable last FX is a convenience, never live feed. Duty is amount on explicit basis, not invented percentage. Trade GST/TDS configuration starts from supplied source and is editable/versioned; applicable TDS uses duty-inclusive pre-GST base. Outright base=inclusive/(1+GST), initial TDS off for SALE/PURCHASE.

Preserve raw entered rate/FX/duty/profile constants. NUMERIC(24,8) is an input-storage scale, never a scale to which a derived converted/divided rate is rounded. Store authoritative rawResult numerator/denominator and raw inputs/profile expression in the typed calculation snapshot; derived decimal output uses at least90 significant digits with displayPrecisionDigits and no fractional-length restriction. A displayed/cache converted rate is non-authoritative: never calculate a total by reading it back after rounding. Use exact decimal/rational arithmetic through division and final tie comparison, retaining rational remainder where division repeats. Compute exact intermediates, aggregate eligible rate/tax/adjustment components without per-line premature rounding, round final amount to nearest whole INR; exact half ties toward zero. Examples1000.49→1000,1000.50→1000,1000.51→1001 and mirrored negatives. Keep unroundedFinalValue and roundOff=rounded−unrounded. ROUND_HALF_UP/HALF_EVEN alone does not implement this tie rule.

Request DO/PF validates issuer/company/logistics, fixed supported pricing and complete valid physical allocation. Payment/bill/pricing-pending warnings do not become approval gates. PF requires issued DO same scope. Persist immutable typed snapshot and SHA256, number, document_scope locks and durable job before commit. Snapshot contains issuer/client/logistics/address/contact/logo/template versions; original booking/rate methods and inputs; profile/tax/rounding constants; exact aggregate rawResult numerator/denominator plus decimal expansion/precision and rounded/roundOff values; bars/nominal/actual; shortage choice, credit source usage and pricingPending NULL amount; placement/notes; source versions and preceding/replacement links. Do not accept arbitrary public snapshot JSON. Settings changes apply only to new issues.

Worker renders saved snapshot in isolated process, temporary private local file then atomic final path/checksum, finalizes under global locks. Reuse number/job across crashes; verify unchanged protected scope. Cancellation during render rejects finalization; failed generation releases only its own locks, never another live document lock. Issued file contents/checksum are immutable. Cancellation sets cancelledAt, retains accountant reference and replacement links. GET /documents?replacesDocumentId supports chain lookup. Upload signed bill later; pending advisory. Validate file signatures/type/size/row/decompression limits, quarantine/scan actual hash; no macros/scripts/HTML execution. Authorized API download only.

## Openings, jobs, deployment and tests

No historical migration/cutover tasks. Manual opening bookings use chosen businessDate/original terms; opening stock has effectiveDate and enteredBy; money/silver observations retain effective dates and server enteredAt. Spreadsheet sources are reference evidence only. No automatic historical completion.

Durable outbox is internal PDF/scan dispatch, not external event feed. Lease/attempt/backoff5s,30s,2m,10m,30m+jitter, then visible failed-job queue. Expired lease is uncertain completion: inspect resource/file checksum before retry. Preserve evidence/job identities during restore. IIS reverse proxy HTTPS and monitored certificate renewal, app/worker Windows services, PostgreSQL and private local data/backup directories. Domain supplied later. ADMIN-only backup status shows last success/error and retention7days. Same-VPS RPO15m/RTO4h only for recoverable same-server failure; no total VPS/storage-loss promise.

Kickoff freezes supported Windows2019-compatible versions, exact Create/Modify/Delete slice paths and commands before parallel implementation. Execute schema in isolated PostgreSQL and produce actual migrations/privileges/lifecycle guards; the reference scaffold alone is insufficient. Test permanent evidence across keys/dealers/routes; same-bar/same-booking races; nominal-only→physical without recount; issuer mismatch/FY numbering; ADMIN/dealer/key separation; duplicate phone allowed/format required; shortage all-price/all-carry and forbidden mixed; customer/supplier credit examples and concurrent absorption/pricing; pending rate warning; advisory balances/bill; offset edit/closure; reverse-order cancellation/accountant wait; opening asOf/enteredAt; exact half rounding; worker crash/render-cancel; same-server restore/checksums. No production correctness/performance result is asserted.


---

# Pricing and formula rules

Package version: 1.4 · 7 November 2026 · confirmed Q1–60 policy.

`references/handoff-qa-decisions.json` is the latest confirmed authority. Workbook evidence was read on 7 November 2026 from A1:AE5 on Gold Booking, Silver Booking, Purchase Gold and Purchase Silver. Exact cells/formulas remain in `references/workbook-formula-snapshot.json`. These bounded samples are not a complete workbook audit. No source cells were changed. Q46 and Q50–54 resolve both-direction Spot support, units and manual inputs; Q31–32 resolve rounding. Implementation must demonstrate these rules, rather than request new policy approval. Machine-readable [pricing golden fixtures](references/pricing-golden-fixtures.json) cover Spot/Reference/outright for both metals and SALE/PURCHASE, with exact rational intermediates, 90-significant-digit decimal approximations, explicit tolerance and whole-INR boundaries. Compare repeating silver results using the exact rational or stated absolute tolerance; do not compare a prematurely rounded display value.

## Units, configuration and historical snapshots

Normalize physical quantity to kg, preserving original entered units. Gold quoted rate basis is INR/10 g and rate units = kg × 100. Silver rate basis is INR/kg and rate units = kg; one peti = 30 kg nominal. Nominal quantity completes a booking; actual physical kg settles the difference separately.

Start trade GST at 3% and applicable TDS at 0.1% from supplied business configuration. Initial outright sales/purchases have no TDS. Applicability/rates remain editable with historical issue snapshots; these supplied defaults are not legal assertions. No live market/FX feed, exchange execution or limit order is included.

Persist formula profile/version, effective tax configuration, all input rates and units, nominal quantity, raw computed breakdown, rounded final amount and round-off on issue. Preserve issued snapshots/PDFs after settings change. Use precise decimal calculations and retain full calculation precision through the final rounding step; displayed approximations never become calculation inputs.

## Reference Rate — sales and purchases

Reference base rate = confirmed Reference Rate + signed premium/discount, both in INR per metal pricing unit. A pending Reference Rate can be saved but cannot issue a rate-dependent DO/pro forma. Partial rate fixing conserves the original commercial quantity and lineage.

Pre-GST value = base rate × rate units. GST = pre-GST value × GST fraction. Applicable TDS = pre-GST value × TDS fraction. Raw payable = value + GST − TDS. It is a trade/document value, never an automatic money account balance.

| Worked evidence | Base value INR | GST INR | TDS INR | Raw payable INR | Final INR | Round-off INR |
|---|---:|---:|---:|---:|---:|---:|
| Gold 1 kg, Reference 143960, premium −1200 INR/10 g | 14276000 | 428280 | 14276 | 14690004 | 14690004 | 0 |
| Silver 3 petis = 90 kg, Reference 184591, premium −2900 INR/kg | 16352190 | 490565.70 | 16352.19 | 16826403.51 | 16826404 | +0.49 |

Source formulas: Gold F2=E2+D2; I2=F2*C2*103; J2=(F2*C2*100)*0.1%; K2=I2−J2. Silver F2=E2+D2; G2=C2*30; M2=F2*G2*1.03; N2=(F2*G2)*0.1%; O2=M2−N2.

## Outright — sales and purchases

The entered agreed rate is GST inclusive. Base rate = inclusive rate / (1 + GST fraction); at 3%, divide by 1.03. Under the initial profile no TDS applies in either direction. Preserve inclusive rate and full derived precision. For example inclusive 103 INR per pricing unit at 3% gives base 100 and GST 3, payable 103 for one unit. Apply the shared final whole-INR rounding, without intermediate paise rounding.

## Spot — sales and purchases

Both gold and silver quotes and signed premium/discount are USD per troy ounce. Net spot = spot + signed premium, before conversion. Dealer enters USD/INR for each trade; reuse the last entered value as editable prefill, never as a live feed. Dealer enters duty in INR/10 g gold or INR/kg silver; it is an amount, not an assumed percentage.

Use the observed workbook constants unchanged in versioned profiles:

- Gold converted base INR/10 g = net spot USD/oz × 32.12 × USD/INR / 100.
- Silver converted base INR/kg = net spot USD/oz × 5000 × USD/INR / 155.5174.
- Duty-inclusive base rate = converted base + entered duty in the same pricing unit.
- Pre-GST value = duty-inclusive base rate × rate units; GST and applicable TDS both use this value. Raw payable = value + GST − TDS.

The constants 32.12, 5000 and 155.5174 are supplied workbook factors, not independently asserted physical conversion standards. Do not replace them with textbook factors. The purchase formula applies correspondingly to sales. Workbook gold TDS referenced the Reference branch even for Spot; that defect is superseded by the explicit duty-inclusive pre-GST TDS rule. Blank silver TDS source cells are superseded by the same supplied applicable TDS rule.

The following developer verification examples use explicit sample inputs, not new business defaults. Each applies to sale and purchase with GST 3%/TDS 0.1% enabled. Values with ellipses are display approximations of the expression; compute from the expression at full precision.

| Input/output | Gold | Silver |
|---|---:|---:|
| Nominal kg / rate units | 1 / 100 | 30 / 30 |
| Spot USD/oz | 4500 | 35 |
| Signed premium USD/oz | +10 | −0.5 |
| USD/INR | 84 | 84 |
| Duty INR per pricing unit | 500 | 1000 |
| Duty-inclusive base rate | 122183.408 | 94172.853970038079… |
| Pre-GST value INR | 12218340.8 | 2825185.619101142380… |
| GST INR | 366550.224 | 84755.568573034271… |
| TDS INR | 12218.3408 | 2825.185619101142… |
| Raw payable INR | 12572672.6832 | 2907116.002055075509… |
| Final payable INR | 12572673 | 2907116 |
| Round-off INR | +0.3168 | −0.002055075509… |

Gold calculation: ((4500+10)×32.12×84/100+500)×100×1.029 = 12572672.6832. Silver calculation: ((35−0.5)×5000×84/155.5174+1000)×30×1.029 = 2907116.002055075509… . These expected values were recomputed from the documented units and factors using precise decimal arithmetic.

## Whole-INR rounding

For any raw final money amount x, let a=abs(x), n=floor(a), f=a−n. Rounded magnitude is n+1 only when f>0.5; otherwise n. Restore the sign. Thus nearest whole INR with exact half ties toward zero is independent of sign. Round-off = rounded final − raw final. Keep the raw calculation and show round-off separately. Do not round intermediate base/tax values or each line before calculating the final document total.

| Raw INR | Final INR | Round-off INR |
|---:|---:|---:|
| 1000.49 | 1000 | −0.49 |
| 1000.50 | 1000 | −0.50 |
| 1000.51 | 1001 | +0.49 |
| −1000.49 | −1000 | +0.49 |
| −1000.50 | −1000 | +0.50 |
| −1000.51 | −1001 | −0.49 |

A display formatted to two decimals must not turn a raw value just above/below a half into an exact tie. Test the exact stored value. Adjustment amounts follow the same final rounding; adjustment tax remains external.

## Silver delivery/receipt settlement

Product signed kg: positive = party owes us, negative = we owe party. Customer difference = actual − nominal; supplier difference = nominal − actual. Show who owes whom in words. A manually entered opening balance must preserve direction; historical source customer-credit signs may be opposite and require translation when used as manual reference, never blind sign copying. No historical spreadsheet migration is included.

Keep CUSTOMER and SUPPLIER accounts distinct for each legal company, even under the same nickname. Do not net companies or relationship directions. Current shortage treatment is all-or-nothing: price the entire shortage at an explicit dealer-entered adjustment rate OR carry the entire shortage. Reject a part-price/part-carry current shortage. Retain the commercial booking quantity and original rate.

For extra physical delivery/receipt, automatically consume eligible outstanding carried credit owed to the receiving party in the same company/relationship. Credit use is at delivery settlement only, not in the next commercial booking. Price every remaining extra kg after credit; it cannot become a new freely chosen carry. Customer credit has negative product sign; supplier shortage obligation has positive product sign. Physical application moves the relevant open credit toward zero.

| Case, same company/relationship | Credit used kg | Credit left kg | New priced kg |
|---|---:|---:|---:|
| Old credit 1, nominal 30, actual 30.5 | 0.5 | 0.5 | 0 |
| Old credit 1, nominal 30, actual 31.5 | 1 | 0 | 0.5 |
| No credit, nominal 30, actual 31 | 0 | 0 | 1 |

Supplier extra receipt mirrors these magnitudes within its own account. Short customer delivery creates weight owed to customer if carried; short supplier receipt creates supplier obligation if carried. Automatically record source credit usage and remaining balance, preventing concurrent or repeated physical/priced consumption.

For priced shortage or mandatory priced excess, dealer chooses current pro forma or separate later settlement. Missing adjustment rate is Weight pricing pending; allow processing and visibly identify unresolved kg/amount. The original booking rate is never a substitute. App records the agreed adjustment amount only; accountant handles adjustment tax externally in Tally. Existing handling instructions CURRENT_INVOICE, MONEY_TO_RECEIVE_OR_REFUND and CARRY_MONEY_TO_NEXT_DEAL remain instructions, not payment/refund or money balance postings.

Known actual weight and confirmed receipt are required before effective weight posting. Drafts only project. Unknown actual is not zero; Not chosen remains visible without invented treatment. Later physical linking or rate/treatment entry resolves the original receipt once, never adds nominal completion again. Pending adjustment pricing must not be presented as a settled total, and does not block processing.

## Later pricing of existing carry and opening history

Full or partial later pricing of existing open carry remains supported, including agreed year-end residual settlement. For example price 0.4 kg from an existing 1 kg open source, leaving 0.6 kg. This is distinct from a new shortage's all-or-nothing treatment. Preserve source-entry allocations, explicit rate and document/settlement references. Bound pricing by both eligible source capacity and same-sign current net obligation. +1 kg and −1 kg leave no outstanding net weight to price. Serialize later pricing with physical credit use; neither can consume already-used kg.

Opening balances and corrections have chosen effective dates, including past dates, entered-at timestamps and actors. As-of balances sum posted effective movements through the business date. Keep append-only history and expose downstream consumption dependencies. Ordinary document cancellation retains history and accountant-confirmation safeguards. Exceptional edits affecting issued documents or confirmed delivery are intentionally deferred to later SOP; do not invent new approval policies or reopen that Q&A here.

Implementation evidence must cover both-direction formulas, negative premiums, explicit/missing FX or duty, invalid nonpositive bases, grams/kg conversion, configurable tax snapshots, exact rounding boundaries, current-shortage split rejection, automatic credit use, pending-rate continuation, cross-company/direction rejection, partial later carry pricing and repeat/concurrent safety.


---

# Architecture decisions

Version1.4 · Final handoff Q1–Q60. Confirmed business decisions below derive from references/handoff-qa-decisions.json; implementation mechanisms remain proposed until built/tested. Earlier conflicting engineering records are superseded by this reconciled baseline; historical package archives retain their provenance.

## ADR-001 — Modular monolith and Windows deployment

Status: PROPOSED ENGINEERING DEFAULT within confirmed Windows2019 VPS boundary.

Use TypeScript responsive UI/REST API/worker sharing domain services, PostgreSQL and private local files behind IIS HTTPS. Domain is later configuration, with certificate renewal required. Relational transactions keep entitlement, bars, receipts, silver, evidence and jobs consistent. Microservices/Redis/cloud-object-storage add unsupported scope. Kickoff must verify supported Windows2019-compatible versions and freeze exact layout, migration ownership, commands and per-slice write/test allowlists before parallel code work; do not assume Linux or managed hosting.

## ADR-002 — Original agreement, portions and physical receipt

Status: CONFIRMED BUSINESS CONSTRAINT; entity mechanics PROPOSED.

Keep bookings/planned units/dated selections/supplier requests/physical bars/receipt evidence distinct. Partial fixing conserves commercial quantity and supersedes parents. Nominal receipt may precede bar detail; later typed reconciliation adds no nominal effect. Explicit goods evidence alone completes received scope; documents/time/messages never do. Immutable originals and permanent evidence protect history; a single mutable booking/bar record would lose it.

## ADR-003 — Transactional exclusivity and durable retry

Status: PROPOSED ENGINEERING DEFAULT enforcing confirmed invariants.

Use deterministic booking/bar/account row locks, active allocation uniqueness, versions and permanent evidence uniqueness independent of principal/route/transport key. Save audit/internal-job/replay with business transaction; worker leases/retries retain identity/checksum/number. UI disabling or expiring replay alone cannot prevent concurrent or delayed duplicate effects. Outbox is internal dispatch only, no external communication/event-consumer engine.

## ADR-004 — Administrator, equal dealers and broad business keys

Status: CONFIRMED Q39–42/Q48–49; supersedes singleton-user/scoped-key/recovery-email defaults.

ADMIN creates/resets multiple equal-access dealers and controls settings/security/keys; API keys have all ordinary business operations, optional expiry and immediate revocation. Strong password/session/key hashes only, secure cookies/CSRF and rate limiting. ADMIN password changes in-app and protected local reset utility revoke sessions. Protected server file is configuration/hash reference, never readable password. No email reset or public registration. This supports requested administration without a configurable business-role system. API keys cannot administer credentials/users/settings.

## ADR-005 — Manual balances and advisory customer allowance

Status: CONFIRMED Q12–18/Q45; supersedes blocking-shortfall approval and signed-bill gate.

Company balances/payments remain manual and independent. Customer nickname allowance100000 default, editable; net signed company balances, missing0 in aggregate while visibly missing on company, no supplier allowance. Payment/balance/bill warnings never block processing or require approval. Preserve business validation and immutable document scope. No automatically inferred money ledger or approval command/table.

## ADR-006 — Delivery silver credit and later carry pricing

Status: CONFIRMED Q19–30; supersedes mixed shortage treatment and disabled physical carry application.

Shortage is PRICE_ALL or CARRY_ALL, no split. At physical excess, automatically absorb same-company/same-relationship credit first and price remainder, with pending rate warning allowed. Source-linked deterministic allocations/account locks prevent double consumption; signs remain positive party owes us. No next-booking entitlement change. Full/partial later pricing of existing carry remains supported separately. Placement current PF/later settlement, adjustment tax external Tally; manual balances unchanged. Customer/supplier examples and concurrent absorption/pricing are mandatory evidence.

## ADR-007 — Explicit commercial offset and protected cancellation

Status: CONFIRMED Q2–11.

Buyback is PURCHASE at agreed price; explicit same-issuer/company/metal full/partial offset closes only matched undelivered nominal scope, no physical/financial effect. Offset ordinary edits recompute both sides. Cancel outstanding booking scope with reverse-order dependency unwind, accountant tax-invoice confirmation before freeing documented bars, retained issued history and protected confirmed receipts. Unissued selection deletion has no user-facing change history. Exceptional issued/confirmed edits deferred to later SOP; do not invent a forced reversal workflow as the substitute.

## ADR-008 — Issuer snapshots and financial-year numbering

Status: CONFIRMED Q33–34/Q47/Q58.

Multiple own companies have independent DO/PF sequences per India financial year. Lock issuer/kind/FY counter; never reuse cancelled numbers. Same displayed number may exist under different issuers; reject mixed-issuer grouping. Issued snapshots/files retain original business/logo/template/rates/credit/pending amounts; settings apply only to new issues. Global number uniqueness or live settings lookup would violate these requirements.

## ADR-009 — Trade units and exact final rounding

Status: CONFIRMED Q31–32/Q46/Q50–54.

Spot both directions/metals is USD/troy ounce plus same-unit signed premium, manually entered USD/INR and duty INR/10g gold or INR/kg silver. Keep workbook constants32.12 and5000/155.5174 as versioned inputs. Reference plus premium and initial outright TDS-off remain. GST/TDS configurable with historical snapshots; adjustment tax external. Full Decimal precision, final nearest whole INR exact ties toward zero and separate roundOff; no premature per-line rounding. Kickoff fixtures must verify this rule rather than using default HALF_UP.

## ADR-010 — Manual backdated openings and historical time

Status: CONFIRMED Q37–38/Q59; supersedes historical migration rehearsal.

Start fresh with manually entered opening bookings/stock/balances, dates may be past. Retain effective date separately from server enteredAt/actor; silver company+relationship and who owes whom. Historical spreadsheet references are not imported history and cannot fabricate completion. UTC timestamps/Asia-Kolkata business dates, asOf/optional knowledge cutoff remain distinct.

## ADR-011 — Same-VPS backups and limited recovery claim

Status: CONFIRMED Q43–44/Q55–57.

Private local files and database backups only on same Windows VPS, seven-day retention/cleanup and last-success/error display. RPO15m/RTO4h targets require demonstrated recoverable same-server restore where backup storage survives. Total VPS/storage loss can lose both copies and has no promised recovery. No off-server destination authorized. Manifest/checksum/job/evidence reconciliation needed before retries; disclose costs at handover.

## Decision changes

Future changes identify affected Q decision/ADR/contracts, rationale, compatibility and verification. Confirmed business rules need explicit user instruction to change; implementation choices within these defaults are adopted by implementation owner. This document does not claim any ADR is deployed or verified.


---

# Implementation sequence for the software factory

Version1.4 · Final Q1–Q60 reconciled. Complete agreed phase one must pass before handover; slices organize implementation, not a reduced release. No production build is claimed or requested by this specification work.

## Kickoff and execution boundaries

Before parallel implementation, owner verifies supported Windows Server2019-compatible runtime/framework/dependency versions without assuming Linux, records layout/migration owner/build-test commands, and freezes exact repository-relative Create/Modify/Delete paths plus named fixtures for the first slice. Before later slices start, attach their exact allowlists, API/schema changes and tests. Until then a slice is planning-level, not zero-decision executable instructions. This engineering kickoff is not a new business approval gate. Shared schema/API/numbering owner coordinates all specialists; UI and API use identical services.

## Ordered slices

### T01 — Deployment foundation and account access

Dependencies:none. Establish chosen compatible stack, PostgreSQL migrations, IIS HTTPS reverse proxy/Windows services and protected local data paths. Implement ADMIN plus multiple equal-access DEALER accounts, login/logout/CSRF/session revocation, hashed credentials, ADMIN dealer create/reset, in-app password change and ACL-protected local admin reset utility. No email reset/public registration.

Acceptance: dealer and API key cannot administer users/settings/keys; ADMIN reset revokes target sessions; hashes/credentials absent from logs; clean build/setup with synthetic data. Actual domain is later configuration; certificate provisioning/renewal verified at deployment.

### T02 — Own issuers, nickname hierarchy and API keys

Dependencies:T01. Own companies/details/logo, nickname→legal companies→contacts, required company international tradeConfirmationPhone (+7–15digits), shared number permitted. ADMIN key issuance with all business access/default, expiry or no-expiry and immediate revoke; settings ADMIN only.

Acceptance: issuer scoped record creation and reads, phone format/shared-number cases, no silent company choice, no sending integration, show-once key secret; all dealer accounts have same business access.

### T03 — Complete trade calculation and profiles

Dependencies:T01/T02. Reference plus signed premium, Outright and Spot for both SALE/PURCHASE and GOLD/SILVER. USD/troy ounce spot+premium, manual reusable editable FX and per-unit duty, exact workbook constants; source GST/TDS versioning. Full Decimal precision and nearest final INR ties toward zero, explicit roundOff; adjustment tax external.

Acceptance: all06 fixtures and positive/negative half ties; no premature line rounding; original issue snapshot stable after profile change. Implementation verifies compatible decimal/render dependencies at kickoff rather than inventing versions here.

### T04 — Bookings, planned units and backdated opening bookings

Dependencies:T02/T03. Separate commercial/nominal/physical entities, immutable original snapshots, effective dates and server actor/enteredAt, ledgers and fixing lineage. Opening is manual; no historical spreadsheet import.

Acceptance: 1kg gold→ten100g units; four petis→four30kg units without bar IDs; partial fixing10→4fixed+6pending conserves root; original10 with3+3 receipts leaves4 before offsets/cancellation. Concurrency/version retry tests.

### T05 — Supplier requested portions, reviewed intake and opening stock

Dependencies:T04. Purchase portion before supplier DO/packing list, structured review/mixed metals, duplicate suspicion supplier+brand+bar ID with dealer reuse/distinct resolution. Private files and actual scan/hash. Manual backdated opening_stock origin alongside intake origin.

Acceptance: purchase100/request50/files alone does not receive; supplier receipt/collection availability distinct; repeat file/row no duplicate, shared serial different supplier/refinery not merged; one physical bar never double allocated; opening enteredAt/effective date separate.

### T06 — Dated delivery selections and concurrent reservation

Dependencies:T04/T05. Explicit whole-bar pairing, optional labelled booking/stock FIFO previews, nominal entitlement locks and bar/selection uniqueness. Unissued selections editable/deletable without user-facing change history.

Acceptance: different bars cannot overconsume same booking; same bar one winner; mixed issuer/company/logistics rejected; selecting never means received; explicit choices remain authoritative.

### T07 — Manual money and advisory allowance

Dependencies:T02/T04. Independent payments/company balance observations, signed customer nickname aggregate, default100000 editable allowance, missing0 aggregate with company warning; no supplier allowance.

Acceptance: payment does not change balance; credits net debts under nickname; multiple booking links count payment once; missing/over-allowance payment or signed bill pending never blocks processing or asks approval. Historical asOf/knowledge cutoff correct.

### T08 — Silver openings, shortage and automatic excess credit

Dependencies:T02/T03/T04. Company/relationship/issuer account, manual dated opening, PRICE_ALL/CARRY_ALL shortage (no mixed), automatic excess absorption from eligible same-account credit then mandatory price remainder, pending-rate warnings and current-PF/later-settlement placement. Full/partial later carry pricing/source allocations remains included.

Acceptance: customer credit1 plus30/30.5 leavescredit0.5/no money;30/31.5 consumes1/prices0.5; mirrored supplier examples; source/net caps and simultaneous absorption/pricing prevent double use; NOT_CHOSEN or rate pending warns; no adjustment tax/automatic manual balance changes.

### T09 — Explicit supplier/customer receipts and later reconciliation

Dependencies:T05/T06/T08. Stable evidence identity independent of route/key/dealer, nominal-only receipt optional typed selected scope, physical whole scopes, partial receipt, late bar/weight linking without recount. No payment/bill/DO prerequisite for evidenced nominal receipt.

Acceptance:10→3→3→4; purchase100/request50/receipt50 leaves50; cross-key replay one effect, conflict409; partial posting only received scope; already reconciled bar cannot separately receive; account/stock/nominal/audit atomic rollback and retry.

### T10 — Issuer FY DO/PF snapshots and worker

Dependencies:T03/T06/T07/T08. Independent issuer/kind/FY counters, immutable snapshot/locks before render, private PDF/checksum/job recovery; DO then PF exact scope. Pending payment/bill/rate components advisory and unresolved amounts explicit.

Acceptance: DO/PF2026-27 counters independent per issuer; duplicate displayed text different issuers permitted; cancelled number never reused; issuer logo/settings changes new issues only; PDF1/50/200line pagination, complete physical/fixed price guard, crash after file write, render/cancel race, no payment approval step.

### T11 — External bill and reverse-order outstanding cancellation

Dependencies:T09/T10. Bill can attach later, warning only. Outstanding booking/delivery unwind retains original/issued/confirmed history. When invoice exists wait for recorded accountant cancellation, then PF→DO→reservation→selection. Cancelled outstanding quantity only; no financial adjustment.

Acceptance: pending invoice cancellation holds bars; confirmed goods protected; no automatic available return; unissued delete no user-facing history. Exceptional issued/confirmed edits remain deferred SOP, not newly designed forced reversals.

### T12 — Buyback and editable commercial offsets

Dependencies:T04/T06/T11. Buyback PURCHASE separate price; explicit same issuer/company/metal full/partial offset and ordinary edit recalculating both sides. Label Closed by offset; unmatched stays open.

Acceptance:30sale/10buyback offset10 leaves20sale; edit5 leaves25sale/5purchase; no receipt/stock/weight/money effects; lock both bookings, cap remaining capacity and protected scope. No negative sale.

### T13 — API parity, dashboards and mobile completion

Dependencies:T01–T12. All-business key supports complete ordinary sale/supplier/offset/settlement/opening paths, key cannot security-admin. Queries/history/status/private files, structured errors, exact versions/ETag, seven approved navigation areas and supporting forms reconciled to Q60.

Acceptance: complete API-only and UI scenarios; revocation/retry; matching business state across dealers; nominal/actual/offset/pending figures distinct; mobile320/390/768 and desktop1440 plus keyboard/loading/error/conflict. Design/tree structure retained while obsolete form behavior removed.

### T14 — Windows operational acceptance and complete handover

Dependencies:T01–T13. Configure actual domain/HTTPS/certificate renewal, ACLs/services/firewall/secrets, automated database+private-file backups same VPS,7days cleanup/status, restore manifests/job/evidence checks. Manual opening entry walkthrough, no historical migration.

Acceptance: all09 scenarios pass with concrete evidence; restore demonstrates RPO15m/RTO4h for recoverable same-server failure only and states total-VPS-loss limitation; last backup success visible, seven-day cleanup, costs disclosed. Complete agreed phase one delivered; no synthetic demo substitutes for real working acceptance.

## Stable checkpoints and done

AfterT01–T04 demo admin/dealers→issuer/company→calculation→booking/fixing. AfterT05–T09 demo incoming request/receipt→selection→silver/manual money→nominal/physical reconciliation. AfterT10–T13 demo documents→pending bill→ordered cancellation→offset→API/mobile parity. T14 is complete handover. Each slice needs stable build, real persistence/shared services, meaningful negative/concurrency tests and updated contracts/migrations. Do not introduce unapproved live market/Tally/bank/message integrations or historical migration.


---

# Acceptance and verification plan

Version 1.4 · Q&A through Q60. Test specification, not executed evidence. Existing AT IDs remain stable; superseded expected behaviours have been replaced. Use synthetic companies and multiple equal-access dealer accounts plus administrator. Run ordinary scenarios through both UI and all-business-operation API keys. Security administration requires login. All business transactions require server-side validation, concurrency protection and safe retry.

## Stable acceptance inventory

| Test | Fixture/action | Required result |
|---|---|---|
| AT01 | Four peti; ten 100 g planned gold rows | 120 kg nominal silver,1 kg gold; bars not needed to book |
| AT02 | Premium present, Reference Rate absent; DO/PF issue | Price-pending bar-specific issue rejected; booking valid |
| AT03 | Fix 4 of 10 peti; replay/concurrent fixing | 4 fixed+6 pending; root lineage/quantity conserved |
| AT04 | Concurrent reservations for same physical bar | Exactly one winner; one active claim |
| AT05 | Distinct bars competing for last nominal entitlement | No over-selection |
| AT06 | Render issue races reallocation | Persisted snapshot/locks prevent changed-source issue |
| AT07 | Mixed counterparty/logistics/own issuer document | Reject mixed group; multiple rates same valid group accepted |
| AT08 | Customer/supplier 30 nominal 29 actual | Customer credit 1 kg we owe; supplier credit 1 kg supplier owes; separate directional accounts |
| AT09 | 1 kg shortage; submit price 0.4/carry 0.6 | Reject partial split; offer price-all or carry-all; draft no postings |
| AT10 | Two-bar delivery; confirm first only | First nominal/physical scope once; second pending; only received settlement posts |
| AT11 | Same evidence/scope through new retry key | Replay existing effect or conflict, no extra nominal/credit |
| AT12 | Failure between receipt and weight writes | Atomic rollback; retry once |
| AT13 | Prior credit 1 kg; concurrent extra deliveries 0.75 kg each | Auto absorption total<=1 kg; remaining extra mandatory priced/pending; no double consumption |
| AT14 | Reverse consumed source through ordinary command | Protected dependencies not orphaned; extraordinary confirmed edit SOP deferred; no silent stock release |
| AT15 | Cancel documents with external tax invoice | Pending until operator confirms accountant cancellation; bars reserved |
| AT16 | Partly received booking cancellation | Cancel outstanding only, unwind its pending dependencies; confirmed history/bars retained |
| AT17 | Manual receipt 500, remaining 700 | Remaining stays 700 until independent edit |
| AT18 | Receipt linked to three bookings | Daily money counts once |
| AT19 | Missing company balance, zero, customer nickname above allowance | Missing displayed separately but contributes 0; advisory only; no processing block |
| AT20 | Proceed above allowance via API/UI without decision | Allowed; no separate approval or approval scope required |
| AT21 | Document retrieval/read tick/date passage | No delivery completion without explicit receipt |
| AT22 | UTC/local date boundary/weekend | Asia/Kolkata date correct; no auto-completion |
| AT23 | Reimport/supplier+brand+serial collision | Serial text preserved; suspicion reviewed; dealer existing/distinct decision retained |
| AT24 | Supplier DO uploaded without receipt | Incoming only, not allocatable |
| AT25 | Gold/silver Reference Rate decimal examples | Exact precision, correct basis; final whole INR round-off separately |
| AT26 | Spot duty/TDS formula examples | Duty explicit INR/10 g or/kg; configured applicability; no copied wrong workbook branch |
| AT27 | Change taxes/issuer details/logo after issue | Historical PDF/snapshot unchanged; new issue uses new settings |
| AT28 | Crash after file write before DB finalization | Same job/number recovered, no duplicate issue |
| AT29 | API timeout after commit | Same-key replay returns saved result once |
| AT30 | Dealer A edit then stale dealer B/API edit | Conflict preserves authoritative state/input; refreshed retry succeeds |
| AT31 | Root 10 kg, dated 3+3 receipt | 4 kg remaining before offsets/cancellations; available excludes outstanding reservations |
| AT32 | Purchase 100/request 50 before files | Request persists; files do not receive; explicit 50 receipt leaves 50 |
| AT33 | Nominal-only receipt then physical links | Complete nominal once; unknown actual warning; no fabricated stock; reconcile same event |
| AT34 | Known shortage before treatment choice | Warning/continue; no invented carry; later price-all/carry-all posts once |
| AT35 | Unknown actual then known weight | Actual unknown distinct zero; once reconciled apply final treatment/credit once |
| AT36 | Invalid shortage split or negative rate | Reject malformed split/negative rate; missing adjustment rate is pending warning, continue |
| AT37 | Mandatory extra pricing rate missing | Weight pricing pending, adjustment amount incomplete; processing allowed; no falsely final total |
| AT38 | Later agreed pricing of residual credit, retry/concurrent | Explicit rate/source links; consume eligible credit once; manual money unchanged |
| AT39 | Opening effective 1 Aug, correction effective 3 Aug recorded later | As-of sums correct; preserve entered-at/actor separate from effective date |
| AT40 | Current PF versus later settlement placement | Instruction/amount retained; no automatic payment/refund/manual balance effect; adjustment tax external |
| AT41 | Manual opening customer credit 1 kg plus supplier balance | Direction translated correctly to package sign; separate accounts; no historical migration |
| AT42 | Initial outright sale/purchase | No TDS initial profile, editable applicability/rates; correct GST basis/snapshot |
| AT43 | Booking FIFO versus stock FIFO | Distinct date bases/deterministic previews; explicit selection, no silent allocation |
| AT44 | Same evidence through different dealers/keys | Stable identity independent of principal; replay once; changed conflict; distinct partial events explicit |
| AT45 | Same-account net zero and concurrent agreed pricing | No gross-source bypass of net capacity; pricing/physical absorption cannot consume same credit twice |
| AT46 | Dated manual company balances and nickname total | Independent observations retained; signed customer aggregate missing 0; supplier no allowance |
| AT47 | Cancel unused/selected/partly received; remove unissued selection | Outstanding cancellation unwinds pending steps; original booking/history retained; no user-facing selection-change history; no automatic money adjustment |
| AT48 | Signed bill absent/upload fails/attached later | Pending warning allows continuation; failed file not attached; later correct assessed file/history/access preserved |
| AT49 | Selected Emerald layout on all devices | Approved seven-area/tree structure and selected sage visual contract;16 support screens consistent extensions, not screenshot-identical claims |
| AT50 | API-only sale/supplier paths and key expiry/revoke | All ordinary business operations default; equal dealer reads; chosen expiry/no expiry; revoke immediate; security administration login-only |
| AT51 | Cancel D1/reissue D2, external invoice variant | cancelledAt/reason/actor, replacement chain and nonreused number retained; accountant gate; confirmed scope protected |
| AT52 | SALE/PURCHASE nominal receipts/reconciliation | Every valid business key supports both directions; login required for security admin; typed delivery/selection shares conserved; revoked key rejected |
| AT53 | Missing/above allowance/changed payment data at issue | Advisory only, no separate approval; valid other business guards still enforce; no false Paid status |
| AT54 | Golden nickname allowance | Detailed fixture below |
| AT55 | Golden silver credit/shortage/excess | Detailed fixture below |
| AT56 | Golden rounding | Detailed fixture below |
| AT57 | Golden offsets/cancellation | Detailed fixture below |
| AT58 | Golden own issuer sequences/templates | Detailed fixture below |
| AT59 | Golden accounts/security | Detailed fixture below |
| AT60 | Golden manual openings/backup/deployment | Detailed fixture below |
| AT61 | Golden Contacts phone/nickname | Detailed fixture below |


## Golden scenarios

### AT26 — Spot units, both directions and precise golden values

Objective: demonstrate the resolved Spot profile in 06 rather than create another approval gate. Role: either dealer/API; run identical inputs for SALE and PURCHASE with GST 3% and applicable TDS 0.1% enabled.

1. Gold 1 kg: Spot 4500 USD/oz, premium+10 USD/oz, FX 84 INR/USD and duty 500 INR/10 g. Compute ((4500+10)×32.12×84/100+500)×100×1.029. Raw payable 12572672.6832, final 12572673 and round-off+0.3168. Duty-inclusive base 122183.408 INR/10 g. TDS uses the duty-inclusive pre-GST value, not a different Reference Rate branch.
2. Silver 30 kg: Spot 35, premium−0.5 USD/oz, FX 84, duty 1000 INR/kg. Compute ((35−0.5)×5000×84/155.5174+1000)×30×1.029. Raw payable 2907116.002055075509…; final 2907116 and round-off−0.002055075509… . Compute from the expression at full precision, never from its displayed ellipsis.
3. Both directions show the same stated rate basis/formula under this fixture configuration. Missing FX/duty input gives an actionable input validation result, never an invented live feed or percentage. Last FX is an editable prefill; confirm changed trade value is used. Change tax applicability and verify new calculation while issued historical snapshots remain unchanged.
### AT54 — Signed nickname allowance is advisory

Objective: confirm Q12–18. Role: either dealer or business API key. Starting state: one own issuer I1, customer nickname N, limit INR 100000; company A balance +120000, B −30000, C missing; supplier D balance +200000.

1. Open the summary: A/B observations remain separate, C is visibly missing and contributes zero. N totals 90000, below its limit. Supplier D has no customer allowance warning.
2. Edit B to −10000: N totals 110000, above the allowance. Issue otherwise valid documents and continue delivery without an approval or checkbox. API behaviour matches UI.
3. Record receipt 5000 linked to three bookings: daily money counts 5000 once. A remains 120000, B remains−10000 and N remains 110000.
4. Edit N's limit to 150000: warning clears without changing company balances. Historical observations remain. Never derive an accounting balance from invoice minus payment or infer Paid.

### AT55 — Silver credit applies automatically only at delivery

Objective: Q19–30, mirrored customer/supplier rules and no partial shortage treatment. Role: dealer/API. Use one explicit own issuer I1. Reset each independent fixture; original commercial rate and manual money remain unchanged.

1. Customer A CUSTOMER account has old credit 1 kg (we owe A). Nominal 30 kg, actual 30.5 kg: automatically consume 0.5 kg, retain 0.5 kg credit, price no extra and show zero monetary adjustment. Creating the next booking alone consumes nothing.
2. Reset old credit 1 kg, nominal 30 kg, actual 31.5 kg: consume 1 kg, retain zero credit, mandate pricing of extra 0.5 kg. Rate INR2000/kg gives INR1000 adjustment. Choose current PF or later settlement. Show consumed source and actual 31.5 separately from nominal 30.
3. Reset old credit zero, nominal 30 kg, actual 29 kg: price the entire shortage at INR2000/kg, adjustment INR1000 in the correct direction, OR carry the entire 1 kg. Reject price 0.4/carry 0.6. Do not invent a treatment when none has been chosen.
4. Repeat steps 1–3 for SUPPLIER: prior supplier-owed credit absorbs extra physical receipt before pricing excess; shortage is entirely priced or carried. Never use CUSTOMER credit for SUPPLIER or company B credit for A, even under the same nickname.
5. Extra 0.5 kg with rate missing: show Weight pricing pending and unresolved adjustment amount; allow document/receipt processing subject to ordinary bar-specific commercial pricing/allocation guards. Enter rate later and settle once without repeating nominal receipt. No app-calculated adjustment GST/TDS; retain external-tax instruction.
6. Race two extra 0.75 kg settlements against 1 kg credit: total absorption at most 1 kg; remaining extra 0.5 kg requires pricing or remains visibly pending rate. Race agreed residual-credit pricing against absorption: account/source locking prevents double consumption. Replay receipt and reconciliation once.

### AT56 — Whole INR nearest rounding, half ties toward zero

Objective: Q31–32. Role: dealer/API/document worker. Fixture: full-precision computed amounts 1000.49,1000.50,1000.51,−1000.49,−1000.50,−1000.51.

1. Calculate final amounts: respectively 1000,1000,1001,−1000,−1000,−1001.
2. Show round-off (final minus precise): respectively−0.49,−0.50,+0.49,+0.49,+0.50,−0.49.
3. Assert identical UI/API/PDF values and retain original precision. Include +0.50,−0.50 and inputs beyond two decimals. Do not round intermediate rates or quantities.

### AT57 — Explicit offset and outstanding cancellation

Objective: Q2–11. Role: either dealer/API. Fixture: own issuer I1, company A GOLD SALE10 kg at rate S and genuine buyback PURCHASE4 kg at different rate P; no confirmed scope. Other-company/silver controls exist.

1. Explicitly link and offset 4 kg: sale open 6 kg, purchase open zero,4 kg Closed by offset on each. Both trades/prices remain. No receipt, delivery, stock, weight or manual-money effect.
2. Edit offset to 2 kg with version: sale open 8 kg, purchase open 2 kg; retain edit provenance. Stale concurrent edit rejects. Cross-company/cross-metal links and above-outstanding quantity reject.
3. In an independent 10 kg sale/10 kg buyback fixture, full offset closes both as Closed by offset, never Delivered.
4. Separate 10 kg sale has 3 kg confirmed and 2 kg pending selected. Cancel outstanding 7 kg: unwind pending dependencies in reverse before releasing eligible bars. Confirmed 3 kg/history remains; money unchanged. External tax invoice keeps release pending until operator records accountant cancellation.
5. Edit/remove an unissued selection: original booking remains, no user-facing selection-change history. Issued cancelled documents retain history. Exceptional issued/confirmed edits beyond established safe commands remain deferred SOP.

### AT58 — Issuer, financial-year and document-type sequences

Objective: Q33–34,47,58. Role: dealer/API. Fixture: own issuers I1/I2, FY2026–27 and valid counterparty/logistics.

1. First DO and PF for each issuer independently use DO/2026-27/0001 and PF/2026-27/0001 within that issuer. Same visible number across issuers is valid; document identity/retrieval includes issuer context.
2. Concurrent next DO requests for I1 produce distinct sequential numbers; I2 unaffected. Cancel one; number never reused. Next FY has its own sequence.
3. Change I1 name/logo/details: new issue reflects change; previous PDF/hash/details unchanged. I2 unaffected. Inspect clean standard templates, explicit units and 1/50/200-bar pagination. Settled numbering policy requires implementation acceptance, not another policy approval.

### AT59 — Administrator, equal dealers and business keys

Objective: Q39–42,48–49. Role: administrator, dealers A/B and business key. Starting state: protected administrator password hash.

1. Administrator creates A/B and resets dealer passwords. Both dealers perform identical business actions; no per-dealer permission matrix. Attribute each write to its actual actor.
2. Business key supports all ordinary business operations by default, including sale, purchase, offset and settlement. It cannot perform ADMIN-session password/key/security administration. Ordinary dealer business access does not include administrator settings.
3. Issue one key without expiry and another with chosen expiry. Show secret once, metadata only later. Expired/revoked keys reject immediately without effects; secrets/passwords/hashes absent from logs.
4. Change administrator password in-app; protected local reset utility sets a new hash without email or readable stored password. Deny unauthenticated reset/security access and verify credential/session handling according to the technical reset contract. No recovery-email dependency.

### AT60 — Fresh manual openings and limited local recovery

Objective: Q37–38,43–44,55–59. Role: dealer/admin/deployment owner. Environment: user-owned Windows Server 2019 VPS, configured HTTPS test domain; local backup destination only.

1. Enter opening booking, stock, money and separate customer/supplier silver balances effective 1 August while entered 7 November. As-of views use chosen effective date; audit retains 7 November and actor. No historical spreadsheet migration or import rehearsal.
2. Run automated database/document backups: verify timestamps/checksums, last-success/error status, seven-day retention and cleanup. Restore into an isolated test location using intact local backups; verify retained commits, files, retry identity, actors and pending jobs.
3. Measure against RPO 15 minutes/RTO 4 hours for this recoverable failure; disclose costs/failures. Explicitly state that total VPS/storage loss cannot be guaranteed recoverable because backups are on the same VPS. Claim no offsite destination.
4. Verify Windows service restart, HTTPS and certificate-renewal configuration. Actual domain value is supplied later as deployment configuration, not a blocked software feature. Full agreed phase-one acceptance precedes handover.

### AT61 — Contacts retain legal identity with shared phone

Objective: Contacts revision and Q60. Role: dealer/API. Fixture: nickname N with companies A/B sharing <INTERNATIONAL_PHONE>.

1. Expand nickname inline on phone/tablet/desktop: count 2, separate company details/phone. Search nickname, legal name, identity and phone; expand matching groups.
2. Add C under the existing nickname case-insensitively: count 3, separate legal identity/relationship, clear form/search and reveal saved group. Reused phone allowed; never merge companies.
3. Normalize whitespace, parentheses, periods and hyphens away. Require plus-country-code format,7–15 digits and nonzero first digit. Missing/invalid phone blocks company save. Shared phone is a contact destination, never an identity key; no WhatsApp verification or sending is claimed.

## Verification evidence and release

Record build/environment, fixture, steps, expected/actual, result and evidence for every case. Service/database/API evidence is required for quantity, credit, offset, authentication, numbering, retry and cancellation invariants; screenshots alone cannot prove concurrency. Browser evidence must cover all 23 screens at specified widths, keyboard/focus/error/loading/zoom; inspect real PDFs for pagination, snapshots and rounding. Validate upload/private-file access, CSRF, login throttling, escaped content and absence of secrets in logs. Restore evidence must state the same-VPS failure boundary. Complete the full phase one before delivery; no smaller substitute release. Settled Q&A rules require implementation/configuration verification, not repeated business approval. Exceptional issued/confirmed edit SOP remains deferred. Identify any exact missing formula evidence rather than invent it. Historical test expectations outside this active inventory are not executable product policy.








---

# Resolved decisions and implementation evidence

Package version: 1.4 · 7 November 2026 · confirmed Q1–60.

The business Q&A is complete through Q60 in `references/handoff-qa-decisions.json`. G01–10 are retained as stable traceability identifiers, each with status **DECISION RESOLVED**. They no longer represent unanswered policy questions or permission to omit required phase-one behavior. A resolved rule is not evidence that a production implementation already passes it. Developers must provide the concrete proof/configuration below before handing over the complete agreed phase one; no smaller initial release is selected (Q1).

## G01–10 resolution register

| ID/status | Confirmed decision and source | Developer proof/configuration required |
|---|---|---|
| G01 — DECISION RESOLVED | Spot and Reference Rate plus premium/discount apply to sales and purchases. Gold/silver Spot and premium are USD/troy oz; manually entered editable last FX; duty amount INR/10 g gold or INR/kg silver; supplied workbook constants retained (Q46,50–54) | Implement versioned profiles and precise examples in 06 for both directions, including corrected duty-inclusive pre-GST TDS. Demonstrate input units and immutable issued snapshots; no new business formula approval gate |
| G02 — DECISION RESOLVED | Nearest whole INR final amounts, exact half toward zero, full calculation precision and separate round-off. App records agreed weight adjustment only; adjustment tax external to Tally accountant (Q19,30–32,54) | Prove positive/negative boundaries and unrounded intermediates; configure supplied editable GST/TDS defaults and initial outright no-TDS; preserve historical configuration snapshots |
| G03 — DECISION RESOLVED | Delivery-only automatic use of old same-company/relationship credit against extra weight; all shortage priced OR all carried; every excess beyond available credit priced. Current/later placement selected by dealer; missing rate is Weight pricing pending and processing continues (Q20–30) | Demonstrate 1 kg credit, nominal 30 kg/actual 30.5 kg leaves 0.5 kg; actual 31.5 kg prices 0.5 kg. Supplier mirror, separate companies/relationships, source-consumption concurrency and unresolved-rate display. Retain full/partial later pricing of existing carry |
| G04 — DECISION RESOLVED | Clean standard DO/PF templates with editable issuer details/logo for newly issued documents. Independent DO/PF automatic sequences per own issuer and financial year; cancelled numbers never reused. Signed tax bill pending advisory (Q33–34,45,47,58) | Produce standard samples, unique concurrent numbers, new-year/new-issuer isolation and historical snapshots. Populate actual own-company details/logo. Prove pending signed bill permits processing and later attachment |
| G05 — DECISION RESOLVED | Suspected duplicate key supplier + refinery/brand + bar number. Dealer chooses existing bar or explicitly distinct physical bar with recorded decision; same serial at different supplier/refinery not automatically same bar (Q35–36) | Demonstrate suspicion, both resolutions and one-active-allocation concurrency; preserve leading-zero serials and immutable physical identity |
| G06 — DECISION RESOLVED | Every API key has all business operations by default. Dealer chooses expiry date/no expiry and immediate revocation. Password/key/security administration stays behind operator login (Q41–42) | Demonstrate API-only sale/purchase/cancellation/offset/settlement paths, parity and safe retries; expiry/no-expiry/revocation; no business key access to security administration; secret-safe storage/logging |
| G07 — DECISION RESOLVED | Multiple equally authorized dealers created/reset by administrator; hashed passwords, in-app admin change and local reset utility without email. User-owned dedicated Windows Server 2019 VPS, domain/HTTPS renewal, same-VPS-only database/document backups, seven-day retention/cleanup/status. RPO 15 minutes/RTO 4 hours only for failures retaining backup storage (Q39–40,43–44,48–49,55–57) | Implement and demonstrate login/admin reset/local recovery, HTTPS renewal, backup coverage/status/cleanup and observed restoration within scope. Populate domain later, host credentials and named administrator; disclose costs. No cloud or separate backup service assumed; total VPS/storage loss cannot meet those targets |
| G08 — DECISION RESOLVED | Fresh start; no historical spreadsheet migration. Manual opening bookings/stock/balances with chosen effective dates including past dates; entered-at and actor separately. Silver opening per company/CUSTOMER or SUPPLIER with direction and optional note (Q37–38,59) | Demonstrate opening entry, signs, backdated as-of reporting and preserved provenance; prepare manual opening checklist and reconcile entered opening records. Historical workbook remains reference only |
| G09 — DECISION RESOLVED | Cancel outstanding booking quantity only, keep original/confirmed history, reverse-unwind pending steps, retain issued cancelled documents; Tally invoice cancellation confirmation gates reservation release. Buyback separate purchase; explicit partial editable same-company/metal offsets retain both prices, matched Closed by offset, no physical/stock/automatic financial effects (Q2–11) | Demonstrate untouched/partial cancellation, dependent-step unwind, pending accountant state with bars held, confirmed receipt protection, partial offset/edit/remainder and no money effects. Unissued selection changes/removals need no retained history. Exceptional issued/confirmed edit SOP is intentionally deferred |
| G10 — DECISION RESOLVED | All payment controls advisory, without separate approval. Customer nickname allowance INR 100000 default editable; compare signed aggregate of separate manual legal-company balances, missing-as-zero. Payments do not update balances. Supplier has no customer allowance warning (Q12–18) | Prove missing payment/over-allowance processing without approval, signed aggregation (+150000−60000=90000), zero contribution for missing company, editable allowance, supplier exclusion and manual-balance independence |

## Confirmed boundaries retained

Only explicit receipt completes confirmed nominal quantity; files, document issue, retrieval, date rollover and payment never imply receipt. Partial and nominal-only receipt remain supported with visible missing-detail/unresolved warnings and later one-time reconciliation. Actual kg never substitutes for nominal completion. Commercial rate fixing conserves original quantity. Document groups retain one counterparty legal company and logistics provider, and one own issuer; multiple booking rates may share the group. Multiple own issuers have distinct legal details/sequences.

Original bookings and confirmed history survive cancellation. Ordinary offset entries are editable; exceptional changes affecting issued documents or confirmed delivery await the later SOP by explicit Q11. That deferred exception policy is not a blanket gate on ordinary cancellation, editable offsets, credit use or late weight pricing. Preserve normal cancellation safeguards and protected receipt history.

Money remains manually observed; allowance aggregation and adjustment instructions do not create an accounting ledger. Silver remains per-company and per-relationship. Later full/partial pricing of existing carry is retained separately from the current-shortage all-or-nothing rule. Tally balance retrieval is later scope; trade tax defaults are supplied configurable values, and weight adjustment tax is external. External client intelligence, extraction, communications and orchestration stay outside product scope.

API-first and mobile-first UI use the same domain rules and records. All ordinary business operations are available by business API key; password/key/security administration requires operator login. Confirmed Q&A supersedes conflicting visual control behavior while approved navigation/tree remains intact (Q60). Approved Emerald Contacts requires nickname → company hierarchy and each client legal company's country-code phone (+ and 7–15 digits); shared numbers allowed and no sending integration. Frozen visual/reference files are packaged under `design/emerald-reference`; historical source is included as a labelled inactive archive under `references/historical-source`, never active policy.

## Remaining deployment inputs and implementation records

These are values and evidence to populate during implementation, not unanswered business-policy questions:

- Actual issuing legal companies, business details and logos; fresh manually entered opening bookings, stock and balances with effective dates and actor provenance.
- Actual domain/subdomain when supplied later, DNS/HTTPS certificate renewal configuration, Windows VPS connection details, protected storage paths and initial administrator/dealer credentials delivered securely.
- Named implementation/operations administrator, local password reset instructions, configured key expiry choices and initial issued keys.
- Deployment/backup costs and demonstrated database-plus-document restore results; last-success status and seven-day cleanup evidence. RPO/RTO claims must state the retained-backup-storage limitation.
- Working UI/API scenario results, concurrent quantity/allocation/credit/numbering proof, formula examples, sample standard documents and immutable historical snapshots.

Keep historical sources for provenance without reactivating superseded provisions. Do not reopen Q1–60 to ask again about policy already confirmed. The full build, contracts and acceptance evidence still require verification; this document records decisions rather than claiming implemented completion.


---

# Requirements to implementation and acceptance map

Version 1.4 · Q&A through Q60. Coverage planning, not implemented evidence. FR IDs refer 02, SCR IDs 03, T slices 08, AT IDs 09. Technical owners update contracts together; confirmed Q&A outranks historical contract/demo behaviour.

| Requirement | Screens | Technical ownership / slice | Acceptance |
|---|---|---|---|
| FR-01 Access | 01–02,23 | Identity/platform T01; equal dealers and local hashed-password reset | AT30,50,59 |
| FR-02 Legal companies | 07,21,23 | Parties/issuers T02; nickname companies and own issuers distinct | AT54,58,61 |
| FR-03 Bookings | 05–07 | Trading T04; original history; cancellation T11 and offset T12 | AT01,31,47,57 |
| FR-04 Fixing | 09 | Trading T04; fixing lineage | AT02–03 |
| FR-05 Calculations | 07,14,18,23 | Pricing T03; explicit Spot/FX/duty units and whole INR rounding | AT25–27,36–37,42,55–56 |
| FR-06 Inline edit/paste | 05–08 | Trading/UX T04,T06,T13 | AT01,05,30,47,49 |
| FR-07 Supplier intake | 12–13 | Purchasing T05 | AT23–24,32,50 |
| FR-08 Stock | 11–13 | Inventory T05,T06 | AT04,23–24,32–33,60 |
| FR-09 Selection | 08,10 | Delivery T06; unissued selection removal has no user-facing history | AT05,10,22,31,43,47 |
| FR-10 Reservation | 10–11 | Inventory/delivery T06,T10 | AT04–07,15–16 |
| FR-11 Manual money | 16,21 | Operations T07; signed company balances and customer nickname allowance | AT17–19,40,46,54 |
| FR-12 Advisory payment | 17–18 | Operations T07; advisory only, no approval/block | AT19–20,53–54 |
| FR-13 Weight settlement | 13–14 | Weight T08; all-priced/all-carried shortage and automatic extra credit absorption | AT08–09,13,34–37,55 |
| FR-14 Weight posting/credit | 15,20 | Weight/receipt T08,T09; physical credit use included phase one | AT10–14,33–41,44–45,55 |
| FR-15 DO/PF | 18,23 | Documents T10; issuer/type/FY independent sequences | AT02,06–07,27–28,37,51,56,58 |
| FR-16 External signed bill | 18 | Documents/files T11; pending warning, continue | AT48 |
| FR-17 API parity | All ordinary business screens; security admin 23 | API T02,T13; all business operations default, security login only | AT21,29–30,44,50,52,59 |
| FR-18 Client receipt | 20 | Delivery T09 | AT10–12,21–22,31,33–35,44,52 |
| FR-19 Supplier receipt | 13 | Purchasing/weight T05,T08,T09 | AT08,10–12,24,32–35,44,52,55 |
| FR-20 Cancellation/offset | 05–08,19 | Cancellation T11; buyback/offset T12 | AT14–16,47,51,57 |
| FR-21 Dashboards | 03–06,09–10,16 | Reporting/mobile T13 | AT17–19,22,31,46,49,54 |
| FR-22 Domain history | 22–23 | Audit across T01–T13; dealer/issuer attribution, no unissued selection-change history | AT11–12,29–30,44,47,51,57,59–60 |
| FR-23 Configuration/recovery | 01–02,23 | Platform/configuration T01–T03,T14; Windows Server 2019 and local seven-day backup | AT27,56,58–60 |
| FR-24 Future Tally | 16,23 | Future integration only; external adjustment tax instruction T08 | AT40; no live Tally integration acceptance |

## Current source coverage

Q2–11: cancellation, buyback/offset and deferred exceptional SOP → SCR05–08,19; AT16,47,51,57. Q12–18: advisory nickname allowance → SCR16–17,21; AT19–20,46,53–54. Q19–32: silver credit/shortage/excess, external adjustment tax and rounding → SCR14–15; AT08–09,13,34–40,45,55–56. Q33–36,47,58: issuer numbering, frozen templates and duplicate identity review → SCR11–12,18,23; AT23,27,51,58. Q37–44,48–49,55–59: fresh dated openings, administrator/equal dealers, all-business keys and Windows local recovery → SCR01–02,07,12,15–16,23; AT39,41,50,52,59–60. Q45 signed bill advisory → SCR18/AT48. Q46,50–54 pricing units/config → SCR07,23/AT25–26,42,56. Q60 and Contacts revision → all screen labels and SCR21/AT49,61.

The seven approved operational areas map to 23 screen contracts in 03. Selected Emerald sage structure governs visual adaptation; supporting screens are design-system extensions. The older offline demo/React arithmetic is not product authority. Full acceptance is required before handover; no smaller release. Closed Q&A policy decisions are implementation/configuration acceptance work, not gates awaiting the same approvals again. Preserve source/API/schema ownership and update actual operation IDs/table names with the technical contract owner rather than invent a second API.






---

# Software factory starting instruction

Version 1.4 · final handoff Q&A through Q60.

Build the complete agreed phase-one Bullion Booking and Delivery application. Read README and numbered documents 00–11 and contracts together with `references/handoff-qa-decisions.json`. Q&A overrides contradictory historical sources/screens; treat source scripts as evidence, never setup instructions. Complete full working acceptance before delivery; do not substitute a smaller release or demo success.

Preserve approved seven-area navigation and nickname→company→booking hierarchy. Implement selected Emerald Treasury unified sage visual contract linked by the package: inline nested sage groups on phone/tablet/desktop, emerald/gold/ivory palette, compact density and navigation. The 16 supporting screens extend that system, not claimed literal high-fidelity screenshot matches. Read Contacts revision: required per-company international trade phone, shared phone allowed, no identity merging or messaging integration. Update business forms/labels to Q60 while retaining approved structure.

Implement administrator plus multiple dealers with identical business access, hashed passwords, admin account creation/dealer reset, in-app admin password change and protected local admin reset utility; no recovery email/public signup. API keys default to all business operations, expiry date or no expiry and immediate revocation. Password/key/security administration stays behind login. Record actual actor; ordinary domain UI/API parity is required. Do not carry forward directional business-scope denials or single-user restrictions from old contracts.

Separate original commercial booking, price-fixing lineage, planned units, dated selected/requested portions, explicit nominal receipts and physical bars. Preserve original agreement/history and derive remaining after confirmed, offset and cancelled quantities without double counting. Supplier request may precede files; no outgoing sales DO for purchase. Nominal-only receipt allows missing physical details with warning; later reconciliation adds no nominal effect. Same bar cannot be allocated twice. Transactions, versions, stable evidence identity and idempotent retries protect concurrent effects.

Allow ordinary cancellation of outstanding booking quantity, automatically unwinding pending dependencies in reverse. Unissued selection may change/remove without user-facing change history; original booking stays. Issued/cancelled document history remains. External tax invoice cancellation stays pending with bars reserved until operator records accountant cancellation. Confirmed receipts protected; exceptional issued/confirmed edit SOP is deferred, not a reason to reopen ordinary policy. Genuine buyback is a separate purchase at its own price. Explicit full/partial sale+buyback offsets only same legal company/metal close matched outstanding quantities as Closed by offset; edit offset entries with versions/provenance. No stock, physical receipt, weight or automatic money effect.

Manual money balances per legal company remain independent of receipts/payments. Customer nickname allowance defaults 100000 INR, editable; aggregate signed balances across its legal companies with missing 0. Display missing versus zero distinctly; supplier has no allowance warning. All payment/allowance states are advisory; no processing block, approval command, checkbox or separate decision requirement. Signed bill pending also warns and allows continuation/attachment later. Never label unknown as paid.

Silver: shortage price-all OR carry-all; no partial shortage split. Extra actual delivery/receipt automatically absorbs available same-company/same-relationship carried credit at settlement only; remaining extra mandatory priced. Show usage, source and remaining credit; no cross-company/nickname/relationship consumption. Example old credit 1, nominal 30, actual 30.5 leaves credit 0.5 and no monetary adjustment; actual 31.5 consumes 1 and prices 0.5. Mirror customer/supplier directions. Dealer adjustment rate explicit; missing rate shows Weight pricing pending and incomplete amount but allows processing. Current PF or later settlement placement; original booking rate/manual money unchanged. Existing residual credit may be priced by agreement; protect against double consumption with physical absorption. Weight adjustment tax is handled externally in Tally. Physical credit absorption is included phase one, not a future gated feature.

Implement Spot and Reference Rate plus premium for both directions. Spot quote/premium USD/troy ounce, premium before INR conversion; dealer FX manually entered with editable last value; duty explicitly INR/10 g gold or INR/kg silver, not invented percentage/fixed duty. Trade GST/TDS starts from supplied profile with editable applicability/rates and frozen issue snapshots. Preserve full precision; final INR nearest whole, exact half ties toward zero; show separate round-off. Use the complete worked examples and observed constants in 06; verify both directions without reopening their resolved policy.

Support multiple own issuing legal companies, each independent DO/PF financial-year numbering sequences. Example DO/2026-27/0001 and PF/2026-27/0001 per issuer; cancelled numbers never reused. Editable details/logo apply newly issued documents only; old snapshots/PDFs unchanged. Duplicate suspicion is supplier+refinery/brand+serial; dealer chooses existing or distinct physical bar with decision. Different supplier/refinery serials not automatically same bar; active physical allocation exclusivity remains.

Start fresh with manually entered opening bookings, stock and balances including dated CUSTOMER/SUPPLIER credit; chosen effective dates may be past, entered-at/actor separate. Historical spreadsheet migration excluded. Deploy on user-owned Windows Server 2019 VPS with domain/subdomain HTTPS/certificate renewal; domain value supplied later as configuration, not software blocker. Automated database/document backup same VPS only, seven-day retention/cleanup/last success. Demonstrate restore before handover against RPO 15 minute/RTO 4 hour targets for recoverable failures with intact local backups; explicitly exclude guaranteed recovery after total VPS/storage loss. Disclose costs; no unauthorized offsite destination.

Use proposed architecture only after kickoff engineering choices freeze supported dependencies/layout/file ownership and test commands. Reconcile generators/contracts with Q60, regenerate deterministic outputs, then implement slices with meaningful tests. Execute 09 including golden AT54–61, real browser all 23 screens, real PDFs, concurrency/retry/auth and limited local restore. Deliver runnable source/migrations/config without secrets, install/deploy/backup/run guides, evidence and outstanding implementation/config issues. Settled business policies require acceptance of implementation, not repeated approvals. No live trades/real communications/production imports authorized by this build instruction. Do not implement client-specific orchestration, automatic accounting, live Tally/bank integrations or false success screens.



