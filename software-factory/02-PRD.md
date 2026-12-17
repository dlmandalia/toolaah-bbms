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

