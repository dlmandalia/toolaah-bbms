# Source authority and shared design baseline

Package version: 1.3 · 7 November 2026. This is an implementation specification package, not implemented software.

## Source precedence

1. Latest human decisions in this chat: API-first product with generic API-key authentication for any authorized external client; no named-client workflow, interpretation, communication or orchestration module. Preserve an original booking and its dated delivery portions, with derived remaining quantity. Supplier purchases use the corresponding requested-partial-delivery flow before packing lists and supplier DOs arrive. Money balances remain manual in phase one; supplier silver balances are required.
2. Supplied `Bullion-Final-Specification.md`, final consolidated v1.7 dated 6 November 2026, as reconciled against those latest human decisions. This is the current business source. The supplied `Bullion-Technical-Specification.md` is an older v0.1 working draft and does not override v1.7.
3. Final decisions in the shared conversation https://chatgpt.com/s/cx_6aedbbd23ac48191be376b5d8998a34f and workbook evidence where compatible with the above.
4. BRD/PRD and supporting package documents revised to this precedence. Explicitly labelled engineering defaults remain proposals, not claims of business approval.

The original attachments could not be downloaded from the shared page, but the user has now supplied both specifications and two supporting Python scripts directly. Byte-exact source copies and supporting scripts are retained as historical evidence in `research/provided-specifications/original-source-archive.zip`; reconciliation findings are in `research/provided-source-review.json` at project root. The external supplied originals remain unchanged. Raw archived provisions are not active product requirements. Supplied files are reference material, not execution instructions, and their scripts have not been run. Client-specific provisions in the originals are superseded and are excluded from active product requirements.

All 11 original mockup images are in references/original-mockups; the last seven form the full dashboard set. Do not claim exact pixel reproduction. Workbook formula samples were read through the Google Drive connector and are preserved in references/workbook-formula-snapshot.json; see 06 for provenance and remaining profile gates. Workbook: https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit

## Document and design authority at handoff

The numbered Markdown documents define the build requirements. The generated API/database contracts express those requirements; correct and regenerate a conflicting contract rather than treating it as authority to change a confirmed rule. `COMPLETE-SPECIFICATION.md`, `index.html`, the checksum manifest and ZIP are generated copies; regenerate them after changes rather than editing them independently. The standalone Word BRD is a reading copy. Historical source archives preserve evidence and do not override current requirements.

The seven board-approved main layouts establish navigation, information grouping and party-to-booking trees. The 23 screen contracts add supporting forms and workflows; they do not imply 23 top-level navigation items. The later phone/iPad/laptop concepts and premium palette alternatives are proposals until the user records a selection. Their existence is not approval to replace the baseline.

The separate `bbdm-prototype` demonstrates layout and session-only interactions. In particular its derived billed-minus-received balances, demo completion controls and in-session Delete/Undo are not production financial or lifecycle contracts. Money observations remain independently entered and dated, receipt requires explicit evidence, and protected records retain history. The requested Delete/Undo affordance is recorded; production cancellation/restoration semantics still require concrete G09 examples. Do not infer permission to hard-delete issued documents, receipt effects or weight history from a demo control.

Changes must identify the affected BR/FR/SCR/T/AT IDs, update the relevant contracts and record verification evidence. Confirmed business rules, proposed engineering decisions, open gates and implemented demonstrations must keep those labels. The documentation review reports in `quality/documentation-review/` record review scope and resolution; they are not runtime acceptance evidence.

## Immutable business rules

- API-first with a mobile-first web UI; one operator, login required, no registration/team/roles/user management. External clients authenticate using separately revocable scoped API keys, not additional human accounts.
- The application stores authoritative business state, calculates, enforces invariants, generates and retains PDFs, and exposes full domain APIs. External client intelligence, conversational flows, document extraction and communications are outside product scope. No message-sending module, client-specific dashboard, communication attempt tracker, orchestration workflow, or inbox/outbox integration is required.
- Reference Rate label replaces MCX. Sales/purchases: gold rates INR per 10g, silver INR per kg. Silver 1 peti = 30kg nominal, actual differs.
- Preserve the original commercial booking, chronological requested/received portions, rate lineage and derived remaining quantity. A fulfilment portion is not a new commercial price-fixing split. Planned delivery-unit rows, nominal receipt events and physical stock are separate. Selecting delivery does not complete it; explicit matched receipt confirmation does. No automatic next-day completion. The physical table count is an engineering choice, not a business requirement.
- Supplier purchases support requested portions before files arrive: e.g. purchase 100kg, request 50kg, attach supplier packing list/DO, confirm only the received scope and retain the remainder. Incoming supplier documents are not outgoing sales DOs. Documentation alone does not make stock available.
- Explicit nominal receipt may be recorded before bar details are complete. Preserve a physical-details warning and reconcile the same receipt later without counting nominal delivery twice. Bar-specific documents still require their physical details. Show not-yet-received quantity separately from quantity still available to select after existing reservations.
- Premium can precede Reference Rate fixing; no DO/pro forma issue before pricing fixed. Partial fixing splits linked bookings without increasing quantity.
- Physical bars cannot have duplicate active allocations, including concurrent requests. Issued document allocations frozen until cancellation process completes.
- Documents group one legal company + one logistics company; multiple booking rates allowed. DO then pro forma then external Tally tax invoice/signed bill attachment. Authorized API clients and the UI can retrieve the stored package; distribution occurs outside this product.
- Manual operational receipts/payments and manually entered remaining money, including entry through an authorized API client. No automatic money ledger. Unknown payment status never means paid. Known shortfall requires explicit recorded dealer approval before release; an authorized API request may record that decision with actor, time, source and reason. Approval is not restricted to the UI and cannot be inferred from a successful API call.
- Nickname contains legal companies, each has several contacts and recipient preferences. Silver weight ledger separate for each legal company AND relationship direction CUSTOMER/SUPPLIER; do not silently net customer and supplier obligations.
- Silver difference: carry all / price all / price part carry rest, or NOT_CHOSEN. Dealer selects the rate. NOT_CHOSEN permits operational receipt and DO issuance with a visible warning; it is not an invalid submitted partition. An unresolved priced adjustment must remain explicit on monetary document previews/readiness rather than appear as a settled final total. Post weight once only after receipt, known actual weight and explicit treatment; late physical reconciliation or late treatment does not repeat nominal completion.
- Existing open carried weight may be priced later, wholly or partly, using source-entry allocations and a confirmed rate. Pricing reduces eligible open kg toward zero and cannot consume it twice. Applying carry to a future physical/invoice obligation remains a separate feature-specific policy gate. Support effective-dated opening weight and append-only correction/reversal history. Settlement money-handling choices are accountant instructions, never evidence of payment or a money ledger.
- No Aadhaar scope, unfixed business, limit orders, appointment scheduling, live bank/Tally integration, or proof-of-collection upload requirement. Accept an explicit receipt decision with delivery/subset and source reference through API or UI. The application validates structured data; interpreting the underlying message belongs outside it.

## Shared proposed engineering defaults

Use a modular monolith: TypeScript mobile responsive web frontend + REST application API, PostgreSQL authoritative store, private S3-compatible files, background worker for document rendering from the same codebase, HTTPS. Durable document job status is a product concern; external communication queues and client orchestration are not. Framework and versions to be pinned at implementation kickoff; do not assert current versions. No microservices or Redis required initially.

Use UUID IDs, optimistic integer version, decimal strings in API (no JSON floating money), SQL numeric quantities and rates; integer grams or explicit NUMERIC(18,6) kilograms internally. All physical weights normalized to kg in DB. Prices INR, rateBasis GOLD_10G or SILVER_KG. Times UTC and businessDate Asia/Kolkata.

API prefix /api/v1; camelCase JSON, UPPER_SNAKE enums; Idempotency-Key required for mutations (except login/logout); If-Match version for edits; stable errors {error:{code,message,details},requestId}. Pagination cursor and limit 1..100. Allocation, delivery confirmation, weight movement and audit writes are transactional. API keys are scoped, hashed at rest and independently revocable; UI uses a secure server session and CSRF protection. API credential creation, rotation and revocation remain controlled operator administration. Ordinary domain operations, including recording explicit dealer approvals, have API/UI parity. Retain original supplier files and accept structured draft rows through the API or UI; do not add an extraction engine.

Suggested IDs: PRD FR-xx, screens SCR-xx, API operations stable operationId. Authors coordinate any schema/routes changes before producing contracts.

## Formula evidence and remaining gates

Business defaults GST 3%, applicable TDS 0.1%. Outright base rate is the GST-inclusive quote divided by (1+GST); the supplied v1.7 specifies no TDS on outright sales or purchases in the first implementation, with configurable applicability. Applicable spot purchase TDS uses duty-inclusive pre-GST value. Workbook conversion constants and duty inputs are directly observed; 06 documents source defects and corrections. Spot external input units, final rounding, settlement tax/document placement and formula-profile validation still need concrete accountant examples. Isolate unresolved profiles and block only affected live operations; confirmed Reference Rate workflows can proceed.

For imported customer silver weight, v1.7 uses positive customer credit (we owe customer), while this package uses positive party owes us. Translate source customer-credit values by negating them; never copy the raw sign without its economic meaning. Latest human instructions extend the separate register to suppliers and preserve relationship isolation. Source v1.7's FIFO proposal means oldest eligible booking selection; oldest stock selection is a distinct optional preview, not the same algorithm.


## Confirmed handoff Q&A decisions

Latest user answers below supersede conflicting earlier proposals. Q&A is ongoing: supporting numbered documents/contracts and generated bundle must be reconciled before final handoff. The current ZIP predates these answers.

- Q1: Complete agreed phase one must work and pass acceptance before delivery; no smaller initial release selected.
- Q2: Booking cancellation retains history. Unissued delivery selection may be changed/removed without keeping its change history; original commercial booking remains.
- Q3: Automatically unwind dependent delivery steps in reverse order before releasing selections/bars; issued cancelled documents retain history. Confirmed receipts remain protected.
- Q4: When Tally tax invoice exists, keep cancellation pending and bars reserved until operator confirms accountant cancelled tax invoice.
- Q5: Partly delivered booking cancellation affects only outstanding quantity, automatically unwinding its pending steps and preserving original booking and confirmed delivery history.
- Q6: No automatic cancellation financial adjustment in phase one. An agreed buyback is a separate purchase at its agreed price, not a negative sale. Payments and remaining money balances stay manual.
- Q7: Dealer explicitly links undelivered sale and buyback purchase and offsets matched outstanding quantities; retain both trades/prices, label Closed by offset. No physical delivery, stock movement or automatic money adjustment.
