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

