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




