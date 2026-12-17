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






