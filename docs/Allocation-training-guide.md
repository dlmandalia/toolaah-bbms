# Allocation training guide for bullion bots

Prepared 15 December 2026 from Dipen's instructions and a detailed read-only interview with Guha in Grok Bot, beginning approximately 13:41 IST. Read [Delivery rules](Delivery-rules.md) and [Booking handoff](Booking-to-delivery.md) first. The [interview checklist](Allocation-interview-prompt.md) records the requested coverage.

## 1. Authority, scope and use

This is a training and discovery guide, not proof that allocation is implemented or permission to operate production. Practice in **Test Delivery**. **LKS Delivery** is the real operations group. All interviews for this guide were read-only; no operational writes were requested.

Evidence labels:

- **OWNER:** Direct instructions from Dipen in this conversation; authoritative for the requested bot.
- **REPORTED:** Guha's description of documented rules or observed sheets. Remote source names below were supplied by Guha; Codex has not independently inspected those remote files or the live production workbook.
- **PROPOSED:** A suggested design/control, not an existing approved implementation.
- **UNKNOWN/BLOCKED:** Do not guess or teach this as a completed procedure.

**OWNER flow:** packing list → allocate whole bars → resolve net variation → proforma invoice → user confirms payment received → DO. Physical receipt is a separate event. A bank API is future work. A user confirmation is already the agreed payment gate, not a proposal awaiting approval.

**OWNER allocation:** minimize each client's net weight variation first; physical bar-number convenience second. Individual numbered bars cannot split. A package may supply several clients through whole bars. One allocation may span packing lists. Excess must be priced; shortfall is priced unless the client insists on exceptional carry-forward outside the booking. Price can be MCX-based or outright.

**OWNER clarification on weight and completion:** A silver booking of 1 PT commits 30 kg. A booking of 32 PT commits 960 kg. The owner cited a 32 PT booking fulfilled with 31 heavier physical petis. The full promised weight was delivered, so the correct pending quantity was zero. The old bot incorrectly left 1 PT open. Calculate pending weight from the promised kg and the actual confirmed kg linked to that booking. Preserve an explicit kg commitment as written. Keep the physical piece count for inventory and traceability. Record allocation, payment, DO, physical receipt and any excess or shortfall settlement as separate events.

### Live silver workbook cross-check

On 15 December 2026, a read-only connector check of the [Bullion Booking workbook](https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit) verified Silver Booking headers A:R, Silver Delivery headers A:T and representative formulas. In Silver Booking, A–E are date, party, peti, signed premium and MCX. F/G are net rate and nominal weight. H contains bar details. I–K are nominal bill, TDS and final receivable. L is the displayed serial, M/N are WhatsApp sender and message time, O is notes, and P–R are invoice, final DO date and delivery status. Silver Delivery C stores one peti per bar row and P holds the booking reference corresponding to Silver Booking L.

The read returned 186 Silver Booking data rows and 569 Silver Delivery data rows. Every read delivery row had one peti, a bar number and a reference present in Silver Booking. Thirteen booking serial values are repeated. Ninety-three delivery rows refer to those repeated values, and 22 of those rows had no unique match after comparing booking date, party, premium and MCX. Store a stable booking ID in PostgreSQL and retain the Sheet reference as source evidence. Hold an uncertain historical link for reconciliation.

Silver Booking row 124, serial 120, records 10 peti. Nine rows in Silver Delivery (446–454) refer to that serial and share an invoice identifier. They total 270 kg nominal and 282.201 kg actual, for +12.201 kg. The booking status reads DELIVERED. This status by itself does not establish that all 10 peti were allocated or physically received. Silver Delivery rows 204–205 have blank premium/MCX and literal net prices in F. That verifies historical direct-price rows exist. It does not establish which inputs or approved calculation should populate F for a new direct-price booking.

## 2. Which records exist today?

**REPORTED — Guha's current operational system:** Google workbook **Bullion Booking**; Silver Booking (SB), Silver Delivery (SD), Gold Booking, Gold Delivery, Purchase Silver, Purchase Gold, Silver Purchase Delivery, Pending Entries, Credit Note Debit Note, and read-only Silver Excess Weight/Pakshal Bullion. Silver Excess Weight is a pivot, not the requested independent client weight ledger. Source: core.md §5; withdrawal-reconciliation.md; Guha's reported headers, 15 December.

**Important distinction:** our separate WhatsApp booking pilot already uses PostgreSQL and platform trial Sheets. Guha's statement that he has no SQL schema concerns his delivery operation/future software, not proof that our booking database is absent. There is no verified allocation SQL schema in this handover. Do not invent table names, migrations, foreign keys or transaction guarantees.

**UNKNOWN:** the separate allocation files called verbally **"1 1 PD"** and **"1 1 bars"**. Guha cannot locate them in his known rules or workbook. Do not rename SD/Gold Delivery to match these phrases or assume equivalence. Their location and exact schemas are implementation blockers.

Current SD stores bar number, client name/legal entity, booked prices, actual kg and booking serial. Dedicated fields for original attachment, packing list, supplier, lot, vault, purity and allocation ID are not established. Their durable storage and identity keys must be designed/verified. Export-only notes are not a substitute for a verified database link.

## 3. Receive and validate packing evidence

1. **Trigger:** a delivery file or instruction in the intended group. Classify the content: packing list, allocation workbook, invoice, DO, payment evidence, or a question. A filename or forwarded file does not authorize new allocations.
2. **REPORTED extraction:** inspect all relevant pages; Guha specifically reports a recent practice of rendering every PDF page because text extraction previously missed evidence. Preserve exact bar numbers as text, leading zeros, original weight precision, unit, packing order, document reference/date and available supplier/vault/metal/purity/lot information. Never silently replace an ambiguous O with 0. Source: packing-list.md §§3–5; files-whatsapp.md §7; Guha's reported 14 December memory.
3. Reconcile printed bar count against extracted rows, and printed total weight against the sum. Keep extraction uncertainty explicit. A disagreement or missing bar ID blocks the affected allocation.
4. Resolve party nickname to the correct legal company, then resolve existing bookings. Do not merge legal companies because names resemble each other.
5. Check selected bars against existing SD K and already invoiced/allotted evidence. A reserved or invoiced bar is unavailable even if the delivery status is blank. If a repeated attachment contains an existing allocation, verify it instead of duplicating it.
6. Same bar number in different suppliers' lists: **UNKNOWN identity scope**. Stop and clarify; do not assume number alone or supplier+number is the approved global key. Likewise, an unallocated-looking row is not proof of ownership or vault eligibility.
7. Retain source references in the reviewed handoff. **UNKNOWN:** the current durable field for every source reference and the retrieval path for original files. Do not discard provenance when translating into rows.

**Stop/reply:** ask one precise question linked to the source file; identify the missing/uncertain evidence. Do not say entries were posted. No live group message is authorized by this guide alone.

### File Processing to Guha workflow

1. **Receive the file.** File Processing takes a packing-list PDF, an existing allocation PDF, or an allocation workbook and keeps its reference to the original WhatsApp message. A packing list supplies candidate bars. An existing allocation supplies proposed bar assignments for Guha to verify. A blank template supplies the output layout.
2. **Return structured evidence.** For PDFs, the OCR model reads each relevant page and returns the document type, printed bar count and weight totals where present, and one record per bar. Each bar record carries the exact ID as text, weight, unit, page and source row. Include source reference, supplier, party, lot and booking reference where shown. Record unreadable or ambiguous fields separately. Read native Excel cells directly.
3. **Validate in Rust.** Check required fields, bar uniqueness, units, and the extracted count and weight against the printed totals where present. Match the legal entity, purchase or sale ledger, and original booking. Check eligibility and whether the bars were previously allocated. Use document content as evidence and apply the configured booking and allocation rules.
4. **Ask when a required fact is missing or conflicts.** Guha replies to the original WhatsApp message with a specific question identifying the page, bar or field. Keep the pending question linked to that file. Apply the user's answer to the affected field, then run the same validations again before proceeding. A clean extraction with an unambiguous booking and eligible bars goes directly to allocation or reconciliation.
5. **Apply the deterministic workflow.** For a packing list, choose eligible whole bars against the booking's remaining committed kg. For a proposed allocation, check the supplied assignments and their kg. Calculate the actual net weight difference. Persist and verify the allocation in PostgreSQL and the corresponding trial Sheet, then populate the approved allocation template from the verified records. A weight variation may require its own fixing question under section 7 before proforma. Allocation and confirmed physical receipt are distinct.

Review the first supplied files together in Test Delivery. Compare the extracted rows and uncertainty flags to the original pages before fixing the handoff format or choosing a model.

**Allocation Excel format:** Treat the owner's supplied allocation workbook as the exact output template, including the Summary and client tabs. Start each allocation from a copy of that template. Update the mapped input cells from verified allocation data in Google Sheets or PostgreSQL, preserve the tab order, formulas, print layout and formatting, and reconcile actual bars, weights and summary totals against the source. Use older workbooks as reference examples until the owner supplies the intended template.

**Confirmed operating sequence:** The client calls to request delivery, and the operator enters the party and quantity in WhatsApp. The request and packing list may arrive in either order. Match the verified request and the specific list before planning. For each requested party, consume the oldest eligible open booking first and select whole bars to minimize the absolute weight difference. Tell the operator how many bars and kilograms were allocated, and request a fixing rate for each unresolved excess or shortfall. A shortfall carry-forward requires an explicit instruction. Generate the allocation workbook after the relevant fixing or carry-forward is confirmed. The workbook precedes proforma, payment confirmation, and DO issuance.

**Rust allocation commands:** The shared engine has a `bullion-allocation` executable. `interpret` accepts a JSON string containing a delivery instruction. An unclear amount such as “580” needs a unit before a plan can proceed. `packing-list-pdf <file>` reads the PDF with Poppler, with whole-page Tesseract OCR when required. `packing-list` accepts structured page text and returns a JSON manifest with original bar IDs, decimal kg, source page and row, printed count and weight, and uncertainties. Model-extracted rows can use the same manifest contract; preserve ambiguity instead of guessing.

`plan` accepts the platform, ledger name and side, a validated manifest, the verified remaining booking kg and FIFO sequence for each eligible booking, any unavailable bar IDs, and either the command or structured party requests. Its per-party result includes an allocation ID, mapped references and bars, variation, and any fixing question. `fixing` converts an explicit rate reply tied to that allocation ID into structured pricing. `workbook <template.xlsx> <output.xlsx>` uses the same plan data and validated fixes, and writes an Excel copy using the approved 16-tab template. The existing template's worksheet capacity limits each file to ten parties, 22 booking lines, and 200 bars. The executable is designed for all three platforms' separate ledgers. WhatsApp pending-request storage, live reads and writes of delivery state, and workbook attachment delivery require runtime integration. The command alone does not post to a ledger or send messages.

**Verified template from Test Delivery:** Use `Silver Allocation - Final - 5331.151 kg.xlsx` inside the owner-supplied final-allocation ZIP as the layout reference. It has 16 tabs, including Summary, New Bookings, Bar Stock and FIFO, Invoice Register, Rounded Bills, Actual Weight Billing and ten client tabs. New Bookings supplies booking references and booked kg. On Bar Stock and FIFO, B is the bar ID as text, C is actual kg and D is the matched booking reference. E–F contain invoice and dispatch facts when independently confirmed. Populate mapped input cells and preserve downstream formulas and layout. Reconcile Summary and each client tab to the underlying bar records. Distinguish packed, dispatched, and confirmed physical receipt; report outstanding commitments in kg. Draft invoices and pre-existing allocation files are evidence for review. They do not authorize live ledger changes.

The 5,331.1510 kg example reconciles 170 bars between the original lot PDF, ten client packing-list PDFs, and the allocation workbook, including each bar's workbook booking reference. The separate 955.6807 kg ZIP has 32 identical bar IDs and weights in the original lot list and the stamped client list. Keep the two lots separate and check booking references against the ledger before using either to post allocations.

## 4. Select bookings and whole bars

**REPORTED:** consume a given client's oldest eligible open booking first; do not choose a newer rate merely because it is financially preferable. This booking-price FIFO is distinct from ordering physical bar serials. No global FIFO across clients was found. Sources: core.md §20; delivery.md §§7–9,13.

Maintain a per-bar link to the original booking serial and its own premium/rate. Multiple bookings at different rates may contribute to one delivery; do not replace them with one blended booked rate in SD. A weighted rate may be needed for settlement, but it does not erase original pricing identity.

For an eligible candidate bar set S against booked nominal weight W, the reported primary objective is:

`gap = sum(actual_kg for selected bars) - W`

`minimize abs(gap)`

Guha reported an older convention of exactly N bars for N booked peti, with one physical bar per Silver Delivery row. The owner clarified that heavier petis can fulfill the promised weight with fewer pieces. Evaluate eligible whole bars against the unallocated kg, and preserve prior allocations. For fulfillment, compare confirmed delivered kg against promised kg. Guha also cited a historical `ceil(kg / 30)` conversion. Preserve the original promised kg without rounding it up. The legacy Sheet uses 30 nominal kg per bar row, so a row-level extra/less total based on physical row count can differ from the booking-level variation. Derive booking-level variation from actual kg minus promised kg.

Net signed bar differences within the correct client's delivery. Never cancel one client's extra against another client's shortfall. Eligibility across metal, purity, vault or ownership is not granted merely because multiple packing lists may be used. Cross-vault pooling needs confirmation; Guha's initial example combined two vaults without establishing this permission.

**REPORTED tie-break:** smaller per-row gaps, then lower bar number, with packing sequence kept where practical. Guha confirmed the text does not define whether smaller gaps means sum of absolute gaps, maximum gap, or something else, nor how two sets of bar numbers compare. **UNKNOWN:** exact secondary mathematical definition, deterministic bar-to-rate assignment when multiple mappings tie, optimization solver/search method and cross-client optimization objective. Guha explicitly withdrew brute-force/DP as prescribed behaviour: these were his proposals. Do not claim a greedy method achieves the global optimum.

Full-price bookings are valid owner-confirmed business cases. The older instruction excluding blank-MCX bookings cannot simply reject every full-price trade; the exact SD full-price mapping is blocked pending a verified formula/template.

## 5. Silver Delivery A:T entry map

**REPORTED current sheet map**, not an approved new schema. `r` denotes the verified target row; formulas such as `=Er+Dr` mean actual row references (for example `=E600+D600`), not literal text containing r. Sources: delivery.md §§5,20; booking.md; Guha's reported live headers.

| Col | Field | Input / formula / blank |
|---|---|---|
| A | Booking Date | Literal date from linked SB A; reported display dd/mm/yyyy |
| B | Name | Literal party name from linked SB B |
| C | Peti | Literal 1 in supported one-bar row model |
| D | Premium | Literal signed premium from linked booking |
| E | MCX | Literal rate from linked booking; full-price mapping unresolved |
| F | Net | Preserve/create approved formula `=Er+Dr`; no literal overwrite; full-price alternative unresolved |
| G | KG | Formula `=Cr*30` |
| H | KG Delivered | Actual source weight, numeric kg; 4 dp display, preserve source precision |
| I | Extra/Less | Formula `=Hr-Gr` |
| J | Delivery Date | Reportedly blank at allocation; invoice-sent date in existing procedure; not physical-receipt proof |
| K | Bar Number | Literal text preserving leading zeros |
| L | Bill | Formula `=Fr*Gr*1.03` (existing nominal-weight bill) |
| M | TDS | Formula `=(Fr*Gr)*0.1%` |
| N | Final | Formula `=Lr-Mr` |
| O | Total Bill Actual | Formula `=Fr*Hr*1.03`; not automatically final approved variation settlement |
| P | Booking Reference | Exact original SB L serial; REVIEW is an old review marker, not authorization to commit an ambiguous allocation |
| Q | Legal Entity Name | Verified legal/GST trade name, not an invented alias |
| R | Invoice Number | Blank until the relevant invoice exists; reported final GST numbering differs from unspecified proforma numbering |
| S | Excess Value | Some rows have `=Ir*Fr`; others blank. **Unresolved: do not standardize or erase it silently** |
| T | Extra/Short Settlement | Blank while unresolved; reported invoice-level settlement text repeated on invoice rows |

Do not paste literal calculated numbers into formula columns F/G/I/L–O. Inspect and preserve existing formulas. Initialize missing approved formulas only in verified new target cells. Four decimal places is a display convention, not permission to silently round higher-precision evidence.

**Safe row selection — REPORTED:** use the first safe row after the last occupied row, considering all relevant content; do not fill gaps, overwrite partly populated rows, or use blind append/row insertion. Inspect bottom pending blocks, pivots, formulas and side tables. Sources: core.md §§5,22. Side-table location is disputed (written U–X versus earlier reported live V–Y); protect all unrelated cells. Exact protected ranges require live metadata inspection. Stop if no safe data row can be identified.

## 6. Original booking updates and states

| SB field | Reported content | Timing / limitation |
|---|---|---|
| H | `BAR (WEIGHT kg, DD-MM)` list grouped by original serial | Conflicting old instructions: at allocation vs after final DO; date may be unavailable at allocation |
| O | Relevant extra/settlement notes | Preserve existing notes; exact new carry handling is not the old PARTIAL rule |
| P | Invoice number(s), comma-separated | Only once actual linked invoice identifiers exist |
| Q | Final DO date | Only at corresponding DO event |
| R | Old `DELIVERED <latest SD J>` / PARTIAL | Ambiguous accounting status; must never alone assert physical receipt |

Sources: booking.md §§5,7,15,32; delivery.md §11. Clearing H when no bars exist is an old reported procedure, not permission to delete valid data during uncertain recovery. Use the connector's clear operation only for an authorized, verified correction.

**Conflict and clarification:** Guha reports a 14 December exchange about invoiced kg appearing as pending. He asked whether to apply the change to all invoiced kg and reports the owner's answer as "Delivered." In the follow-up he interprets this as **invoiced = delivered for accounting/pending reports**, not proof of physical receipt. Codex has not independently read that message; it is secondary evidence, not a new owner instruction in this conversation. Guha says whether it changes SB R is still unknown. Preserve the current conversation's physical-receipt distinction. The exact R meaning, H update timing and physical-receipt storage remain blocked.

The current sheets lack an established proforma/payment state schema. Record no fabricated invoice numbers, payment confirmations or receipt dates. **OWNER:** a user confirms payment; authorized identity, invoice matching and durable confirmation fields still need specification.

## 7. Net variation and settlement

**Owner workflow clarification:** After calculating the net weight difference for the specific customer delivery, Guha asks for the fixing price for excess or shortfall. Accept an MCX rate plus signed premium or an explicitly quoted outright rate, using the same price interpretation as Booking. Link the price reply to that specific delivery and weight difference. A price reply supplies a rate for settlement and does not change the original booking rate. Keep an explicitly agreed carry-forward distinct from a price fix.

**Applies to both purchases and sales:** Use the same booking, packing-list validation, allocation, actual-kg reconciliation and variation fixing workflow. For a purchase, the supplier sends the packing list and the actual kg are received against the purchase booking. Record the allocation, weight difference and fixing in the purchase ledger. For a sale, post the same kinds of events to the sales ledger. Use separate ledger balances and confirm the exact purchase Sheet mapping before adding writes.

**Verified Sheet locations:** Silver Delivery I contains each row’s weight difference, S is the older excess-value field, and T stores settlement notes. Silver Booking O contains related notes. Neither checked tab has a dedicated “Silver Delivery Type” header. Silver Delivery T520 and Silver Booking O157 document the same five-peti delivery, with 153.4824 kg actual against 150 kg nominal and a confirmed rate of 160,893 minus 3,200, or ₹157,693/kg, for the 3.4824 kg net excess. Silver Delivery T521 records a 0.5651 kg shortfall with carry-forward versus price difference still pending even though an invoice rate was recorded. The recorded invoice rate alone does not settle that shortfall.

**OWNER:** excess always priced; short priced by default; exceptional insisted carry moves to a separate client weight ledger outside booking. Never leave it silently inside the original booking under the older PARTIAL practice.

**REPORTED historic pricing:** extra kg at agreed delivery-day MCX+premium; short cash difference `(delivery-day rate - kg-weighted booked rate) * short kg`, credit to client if price rose and debit if price fell. Sources: delivery.md §§20–21; booking.md §28. Owner has also allowed outright pricing; its exact representation is unresolved here.

Reported T format: `inv <number> | <N> peti combined | net EXTRA/SHORT <kg> | billed/price diff @<rate>`, repeated on each row of that invoice. Repeated text is descriptive, **not multiple settlement charges**. Do not sum the repeated settlement N times. Exact grouping when one invoice spans multiple deliveries or entities requires definition; do not net across legal entities.

Guha's follow-up confirms documented scope is **per delivery, per party**, with combined rows linked by invoice number; the exact key is not implemented/defined. In particular, SD B (nickname) versus Q (legal entity) is unresolved. His proposed Q+invoice key, or Q+delivery-date before invoicing, is only a proposal. A date-only grouping can merge distinct deliveries and J is blank at allocation; do not silently adopt it. A stable allocation/delivery identity is still needed.

**BLOCKED accounting:** S and O use booked rates while the settlement rule refers to delivery-day prices. Do not add S, O and a separately priced extra together without a reconciled calculation. GST/TDS applicability to variation/CN/DN, rounding, exact CN/DN columns, final invoice presentation and proforma identifier mapping require clarification.

**Follow-up: known CN/DN headers** (reported booking.md §28 and matching live headers), in order: Date; Note Type; Party; SB Serial; Reason; Qty (kg); Booked MCX; Squared-off MCX; Diff / kg; Amount (Rs); Direction; Source; Note No.; Status. This existing record was made for quantity cuts/square-offs. Mapping weight-shortfall settlement's booked/delivery-day rates into its Booked MCX/Squared-off MCX fields is **UNKNOWN**; do not equate net rates including premium with MCX fields. Proforma numbering is likewise unknown; Guha has not observed an existing proforma number.

**Separate carry ledger — OWNER requirement, storage UNKNOWN:** preserve client/legal company and weight owed, original allocation evidence and subsequent clearance. No existing table/tab/schema has been confirmed. Proposed durable entries would record source, weight, metal/unit, event type and linked future delivery/adjustment/pricing, but these are design suggestions, not existing column names. Never zero a balance without a linked authorized clearance.

## 8. Exact write safety and recovery boundaries

**REPORTED protocol** (core.md §§22,27; sheet-lock-usage.md):

1. Prepare and validate the intended allocation and exact cell diff before writing.
2. Existing practice sends a message before the write. Treat this as acknowledgement/proposal only; never claim successful posting before read-back.
3. Acquire the shared operational sheet lock. Guha quoted `sheet-lock run --owner sugriva --ttl 60 --wait 15 -- <cmd>` as a documented example; earlier he described owner guha. Verify the actual command/owner/renewal protocol instead of copying an identity blindly.
4. Under lock, re-read bookings, candidate bars and target ranges. Recheck identity, remaining capacity, duplicate messages and existing invoices. Recompute the plan if state changed.
5. Back up the exact before-state and formulas. Guha reports both a Drive copy and local backups in `/workspace/bullion/backups`; these are remote operation paths, not local project paths.
6. Write only verified ranges through the supported update API. Old integration uses USER_ENTERED. Preserve text identifiers and prevent untrusted extracted text from being interpreted as formulas.
7. Read back values **and formulas**, compare the exact expected diff, bar counts, total kg, booking links and untouched cells. An accepted API request alone is not proof of a correct entry.
8. Release only your own lock through its actual protocol. Record source message ID, ranges, before/after evidence, backup reference, formula results and verification outcome.
9. Only after verified persistence, confirm the actual recorded allocation and net difference. Distinguish created versus already-present versus held/failed.

Guha reports lock exit codes 2=busy, 7=lost, 4=not holder; verify them against actual tooling before automation. On lost ownership, stop writes and re-read. Do not keep writing on an expired lease.

**UNKNOWN actual tested rollback:** Guha's initial answer proposed restoring touched cells from backup. Do not teach automatic restoration over another writer's changes. On uncertain/partial success, reacquire valid ownership, re-read and identify which exact changes landed; preserve audit evidence and hold for reconciliation. Any repair must compare current cells to the failed operation's expected state and avoid unrelated updates. Multi-step Sheet writes/booking updates/messages are not one database transaction. A proposed batch call is not proof of an end-to-end atomic workflow.

Guha confirmed in the follow-up that **the shared lock does not stop human editors**, that snapshots are CSV/JSON by purpose/range, and that there is **no tested automatic restore procedure**. Restoration needs a clear go-ahead and must not overwrite later edits. He also clarified that the pre-write WhatsApp message is only an acknowledgement/proposal; successful completion or a success reaction follows exact-cell read-back. Distinguish a file-read acknowledgement from a posted-entry success reaction.

Repeated WhatsApp message IDs or already-present rows: verify instead of duplicate. Identical files re-sent under new message IDs also require content/record reconciliation; message-ID dedupe alone is insufficient. Do not assume party+quantity+day proves two real trades are the same transaction.

## 9. Corrections, freeze points and exports

**REPORTED:** invoiced bars are already allotted and may not be silently reallocated; do not reuse them because a status field is blank. Correct only instructed fields while preserving original serial identity. Wrong booking serials are VOID with reason, not deleted or reused. Post-entry WhatsApp edits require a new correction message. Sources: allotment.md §15; booking.md §§15,33; core.md §24.

**UNKNOWN:** authorized reversal/reissue process after invoice, payment or DO; release of bar reservations; exact cancellation audit/state fields. Hold the affected operation and obtain a specific authorized correction rather than invent credit-note/reissue behaviour.

**REPORTED requested export:** one date per workbook, all parties, version increment per request/day; Summary → Rounded Bills → party tabs in approved/sample order → Packing List → Unallocated Stock → date Allocation → Invoice Register. Existing process requires checker PASS before external sending. Sources: allotment.md; packing-list.md §7. This interview does not authorize exports or live sends.

Trace fields connecting SD row, original serial, bar, weight, invoice and source packing list are desirable, but Guha marked portions as **PROPOSED**, not observed current export columns. Inspect a real template before teaching exact export writes.

**Observed sample columns reported in the follow-up:**

- Party tab: Source Sr No, Bar No (text), Weight (4 dp), Booking date, Lot.
- Packing List tab: Party, Peti No, Source Sr No, Bar No, Weight, Booking date, Net Rate, Rate incl GST, Rounded Invoice (first row of each lot only).
- Invoice Register: one row per booking, with a placeholder invoice number.
- No explicit SB serial column exists in that sample; a lookup is required. SB serial, SD row, source message/list IDs, vault and invoice trace columns are proposed enhancements, not established sample fields.

Guha reports original files on the remote WhatsApp VM at `statics/media/<group>/<date>/`, cached copies in `/workspace/whatsapp-gowa/media-cache/` and working folders in `/workspace/bullion/`, with message IDs in `push.log`. These are remote reported paths, not verified local paths. He found no retention policy, file hash or SD source-file link. Do not assume a cache is permanent provenance storage.

## 10. Worked example: two booked rates

All values below are fictional and illustrate the supported MCX-based row arithmetic. They are not transactions. Available stock is assumed eligible and at one compatible vault.

Original client ALPHA / legal entity ALPHA TRADERS LLP:

| Serial | Booking date | Peti | Premium | MCX | Booked net/kg | Already allocated |
|---|---|---:|---:|---:|---:|---|
| 901 | 01/12/2026 | 1 | -3000 | 150000 | 147000 | None |
| 905 | 03/12/2026 | 1 | -2800 | 151000 | 148200 | None |

Stock: B1001=30.4100 kg; B1002=29.8000 kg; B1003=31.2000 kg. For exactly two supported silver rows, candidate totals are 60.2100, 61.0000 and 61.6100 kg. Select B1001+B1002: smallest absolute gap to 60 kg, **+0.2100 kg**. B1003 remains unallocated. Guha illustrates B1001→901 and B1002→905 and explicitly confirmed in the follow-up that this permutation was arbitrary/example-only. No general bar-to-rate mapping rule is established. The subset and aggregate extra can be known while committing per-row rate mapping remains blocked.

| Col | Row r, serial 901 | Row r+1, serial 905 |
|---|---|---|
| A | 01/12/2026 | 03/12/2026 |
| B | ALPHA | ALPHA |
| C | 1 | 1 |
| D | -3000 | -2800 |
| E | 150000 | 151000 |
| F | Formula E+D → 147000 | Formula E+D → 148200 |
| G | Formula C×30 → 30 | Formula C×30 → 30 |
| H | 30.4100 | 29.8000 |
| I | Formula H−G → 0.4100 | Formula H−G → -0.2000 |
| J | Blank at allocation | Blank at allocation |
| K | Text B1001 | Text B1002 |
| L | Formula F×G×1.03 → 4542300 | Formula F×G×1.03 → 4579380 |
| M | Formula F×G×0.001 → 4410 | Formula F×G×0.001 → 4446 |
| N | Formula L−M → 4537890 | Formula L−M → 4574934 |
| O | Formula F×H×1.03 → 4604378.10 | Formula F×H×1.03 → 4548850.80 |
| P | 901, actual serial format to verify | 905, actual serial format to verify |
| Q | ALPHA TRADERS LLP | ALPHA TRADERS LLP |
| R | Blank at allocation | Blank at allocation |
| S | Preserve approved existing behaviour; unresolved | Preserve approved existing behaviour; unresolved |
| T | Blank until settlement resolved | Blank until settlement resolved |

Verification: exactly two distinct selected bars; 60 nominal kg; 60.2100 actual kg; 0.2100 net extra; each bar linked to exactly one original serial; booked prices unchanged; B1003 untouched; unrelated/formula cells preserved.

If the client agrees variation rate 149500/kg, net extra base is `0.21×149500 = 31395`. Tax/rounding/final invoice composition remain blocked; O is **not** an approved final invoice computation for this case. Once a real invoice exists, its identifier may populate SD R and SB P under the verified procedure. Guha's illustrative final invoice is GST/26-27/999 dated 05/12/2026; do not invent such identifiers. Proposed SB H strings after a confirmed appropriate dated stage are `B1001 (30.4100 kg, 05-12)` and `B1002 (29.8000 kg, 05-12)`. H timing remains unresolved; Q remains blank before DO. No physical-receipt claim is created.

Short illustration: 30 kg booked at 148000/kg, 29.7 kg allocated, settlement rate 150000/kg gives historical cash-difference credit `(150000−148000)×0.3=600`, before unresolved tax treatment. If the client insists on carry, record 0.3000 kg metal owed in the separately defined client ledger, not a duplicate booking. Its actual entry columns are not established.

Multi-list illustration: two eligible lists at the same compatible vault may supply B1001 and B1002 to the same client. Retain each source list reference; do not infer cross-vault pooling permission from cross-list permission.

## 11. Training scenarios and required outcomes

| Scenario | Expected action |
|---|---|
| Repeated source message or same allocation PDF re-sent | Reconcile existing rows; no duplicate bar assignment or second settlement |
| Same bar number appears for two suppliers | Hold identity collision; ask, do not invent uniqueness key |
| One party nickname matches two legal companies | Ask which entity before selecting bookings |
| Older eligible booking has worse rate than newer one | Preserve reported per-client booking FIFO; no rate cherry-picking |
| Two rates in one delivery, one bar extra and one short | Keep bar-to-booking rates; net kg once within the correct client/delivery scope |
| 32 PT booked and 31 heavier physical petis deliver the full 960 kg | Report zero quantity pending. Retain all 31 physical petis and their weights. |
| Open MCX/premium or full-price deal with blank MCX | Do not invent rate or reject full price automatically; use verified supported mapping or hold |
| Unclear O/0 in bar ID or count/weight mismatch | Ask using source reference; do not silently correct |
| Write times out after some changes may have landed | Re-read under valid lock, reconcile, no blind replay or backup restore |
| Corrected invoice changes an already invoiced bar | Freeze affected allocation; request authorized correction procedure |
| Extra versus shortfall | Extra always priced; short priced unless client explicitly insists on separate carry |
| New gold size differs from 100 g template | Hold unsupported mapping; do not change formula to force it |
| DO sent but no identified receipt confirmation | Report DO stage only; do not assert physical receipt |
| Multiple lists from different vaults | Establish eligibility/collection rules first; no automatic pooling |
| Group says OK after several unrelated proposals | Match approval to the linked question; not blanket authorization |

## 12. Gold and remaining implementation blockers

**REPORTED gold:** A–P delivery template, C bar count, G=C×0.1 kg, P quality; prices per 10 g so existing bill uses F×kg×100×1.03 and TDS uses F×kg×100×0.001. Blank guards exist. These formulas describe the current 100 g template; they do not authorize hard-coding all gold to that size. Preserve formulas. Serial/booking links, legal entity, invoice, settlement and variable-size mapping are incomplete; no live gold delivery has been verified by this interview. Source: booking.md §23; Guha's reported headers.

Before another bot can execute precisely, resolve: actual external allocation files; verified live schemas/protected ranges; durable source/stock identity and eligibility; exact bar-count/mapping/optimization tie-breaks; full-price mapping; H/R/J stage semantics; proforma vs GST identifiers; variation tax/rounding/CN/DN; separate carry ledger; payment confirmer/matching/audit; post-issue corrections; reliable partial-write recovery; gold links/units. A comprehensive interview cannot turn undocumented decisions into facts.

## 13. Prompt to teach another bot

> Read docs/Booking-to-delivery.md, docs/Delivery-rules.md and docs/Allocation-training-guide.md. Treat OWNER instructions as authoritative and REPORTED rules as secondary evidence. Explain a dry-run allocation from packing list to per-bar entries and booking links. For every field identify its source, literal/formula/blank status, validation and resulting business state. Use the fictional two-rate example and the scenario table to demonstrate understanding. Name every UNKNOWN that blocks execution; never choose undocumented bar-to-rate assignments, merge legal clients, pool incompatible vaults, fabricate SQL columns, alter booked prices or mark physical receipt from an invoice/DO. Keep proposed designs visibly separate. Do not write records or send messages during training. Only claim a supported operation is complete after verified persistence in an authorized test.
