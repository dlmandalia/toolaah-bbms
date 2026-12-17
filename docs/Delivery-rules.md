# Delivery rules and discovery

Updated 12 December 2026. Start with Booking-to-delivery.md for the booking pilot handoff.

Expanded on 15 December 2026: [Allocation training guide](Allocation-training-guide.md) records the detailed Grok interview, every reported Silver Delivery column, booking-update timing, write/read-back/recovery procedure, worked examples, training scenarios and unresolved decisions. It distinguishes Guha's operational Sheets from our separate PostgreSQL booking pilot; no allocation SQL schema was verified.

## Authority

The owner's direct instructions in this delivery conversation are authoritative. Grok Bot replies are secondary evidence, not permission to change these instructions. Record conflicts for the owner; do not silently substitute older rules. This document records business discovery, not an implemented or production-verified delivery system.

## Owner-confirmed rules

1. The fixed stages are Allocation, Invoice, and DO. Receive the packing list, allocate, resolve weight variation pricing, create the proforma invoice, wait for payment received, then issue the DO.
2. The bot chooses the bars. Minimizing weight variation against the client's booked quantity is the primary goal. Convenient bar serial-number sequences for vault handling are secondary. First-come-first-served was described as usual practice. Do not confuse physical bar-number convenience with consuming a client's original booking serials/rates in FIFO order; the owner has not explicitly authorized choosing newer booking rates. The exact optimization objective across multiple customers and tie-breaking remain to be specified.
3. Bars are indivisible and retain their bar numbers. A package may supply multiple clients by distributing its whole bars. A client's allocation may span packing lists; this is allowed but rare, usually when a list is short.
4. A silver booking of 1 PT commits 30 kg. Calculate open quantity from the promised weight and actual confirmed delivered weight for the linked booking. For example, 32 PT commits 960 kg. If 31 heavier physical petis deliver the full 960 kg, quantity pending is zero. Keep the physical count and the net excess or shortfall separately.
5. Excess weight must always be priced. Shortfall must normally be priced before invoicing. Only if a client insists may the shortfall be carried as metal owed.
6. Variation pricing has two options: MCX-based pricing or an outright full price. Detailed variation premium, tax, rounding and invoice arithmetic are not yet confirmed here.
7. Carried shortfall is maintained separately, client by client, outside the booking. It may clear through later metal delivery, adjustment in future sales, or pricing and settlement at year-end. "Cut it down" means price it, not write it off. A separate database per client was the owner's phrasing; physical database separation versus a client-keyed ledger is an implementation decision still open.
8. The owner referred to separate allocation sheets as "1 1 PD" for silver and "1 1 bars" for gold. Exact file/tab spellings and schemas need verification.
9. Payment receipt is currently confirmed by a user. That confirmation is the current payment gate before issuing the DO. A bank API will provide payment verification in a future phase; it is not a dependency for the initial delivery workflow. The bot must distinguish payment awaiting confirmation from payment confirmed and associate confirmation with the relevant delivery/invoice. The exact permitted confirmers and matching details remain to be defined.
10. Purchases and sales share the same booking and delivery execution. The transaction side determines the ledger. For an incoming silver purchase, the supplier provides the packing list. Match its bars to the original purchase booking, compare actual kg with the committed kg, and ask for the fixing price on any net excess or shortfall, using the same price interpretation and settlement workflow as a sale. Preserve the original booking terms and keep purchase and sales balances separate.

## Grok Bot discovery: secondary evidence

Read-only interviews conducted through the already-open Grok Bot app with Guha (Bullion Delivery) and Nala (Skills & Rules Master), 12 December 2026 around 18:10–18:12 IST. They were instructed to reply only in their chats, read existing evidence, omit secrets/customer-specific payment data, and make no rule, sheet, document, trade, messaging, or routine changes. Both supplied answers and reported no changes. The references below are their reported remote sources, not local files inspected by Codex. Guha reported reading live workbook headers/formulas; Nala reviewed written rules. These reports have not been independently reconciled against the live workbook by Codex.

### Workbook and allocation evidence

- Guha reports the live Google workbook is **Bullion Booking**, with tabs Gold Booking, Silver Booking, Purchase Gold, Purchase Silver, Silver Excess Weight, Silver Delivery, Gold Delivery, Pakshal Bullion (read-only), Pending Entries, Credit Note Debit Note, and Silver Purchase Delivery. Source: remote core.md line 5 and Guha's reported 12 December live read.
- Neither bot located the owner's separate allocation sheets named verbally "1 1 PD" / "1 1 bars" in that workbook or their rulebook. They must not be assumed to be Silver Delivery / Gold Delivery. Exact external allocation files remain unknown.
- A separate post-allocation Excel format has Summary, Rounded Bills, per-party tabs, Packing List, Unallocated Stock, date allocation, and Invoice Register. Guha reports one historical sample has 18 tabs including 12 party tabs and no booking-serial column. This is an observed sample, not a required fixed customer list. Sources: packing-list.md line 7; samples/packing-list-format-notes.md section 1; allotment.md lines 3–7.
- Guha says operations often supplied preallocated workbooks or invoice/DO bundles; the existing bot reconciled and recorded them, rather than choosing bar combinations itself. This differs from the requested bot's allocation responsibility.

### Reported silver schema

Silver Delivery is one row per bar. Guha's reported live headers/formulas:

| Column | Meaning or existing formula |
|---|---|
| A | Booking Date |
| B | Name |
| C | Peti, normally 1 per row |
| D | Premium |
| E | MCX |
| F | Net, E + D |
| G | Nominal kg, C × 30 |
| H | Actual kg delivered, displayed to 4 decimal places |
| I | Extra/Less, H − G |
| J | Delivery Date |
| K | Bar Number, text preserving leading zeros |
| L | Bill, F × G × 1.03 |
| M | TDS, F × G × 0.1% |
| N | Final, L − M |
| O | Total Bill Actual, F × H × 1.03 |
| P | Booking Reference, Silver Booking serial or REVIEW |
| Q | Legal Entity Name |
| R | Invoice Number |
| S | Excess Value, I × F |
| T | Extra/Short Settlement |

These are reported existing formulas, not newly approved tax or accounting rules. Guha says the written delivery.md line 5 stops at Q and misidentifies a stray side table as U–X; his live read places it at V–Y. Nala could not confirm R/S from the rulebook. Verify actual schema before implementation; do not write to side tables.

Silver Booking reportedly has H bar details, L booking serial, P invoice numbers, Q final DO date, R delivery status; M/N source sender/time and O notes. Delivery links SD P to SB L. One delivery may span multiple booking serials/rates, with each bar retaining its linked booking's pricing rather than blending all rates. Sources: delivery.md line 7; booking.md lines 5, 7, 17.

### Reported gold schema and limits

Guha reports Gold Delivery A–P: booking date, name, bar count, premium, MCX, net, nominal kg, actual kg, variation, delivery date, bar number, bill, TDS, final, actual bill, quality. Current template uses 0.1 kg per row (10 rows/kg), quality 999, and prices per 10 g. F/I/L–O have blank guards. Reported arithmetic: G=C×0.1; L=F×G×103; M=F×G×100×0.1%; N=L−M; O=F×H×103. This is template evidence, not confirmation that all gold must be 100 g bars.

Guha reports no booking reference, legal entity, invoice, or settlement fields equivalent to silver; Gold Booking also lacks a booking serial. He reports the existing gold delivery rows had blank actual weights, bar numbers and dates. Gold delivery operation therefore remains unverified. Sources: booking.md line 23; playbook.md line 111; Guha's reported live read. Do not transfer the silver schema blindly to gold.

### Packing list and allocation controls

- Classify PDFs, images and text by contents, not filenames. Extract exact bar numbers, weights, packing sequence, lot/source references. Preserve leading zeros; distinguish digit 0 from letter O. Scanned PDFs may need image inspection. Never invent missing bar numbers or weights. Sources: packing-list.md lines 3–5; files-whatsapp.md line 7.
- Reconcile bar count and weight total to supplied evidence. Check every bar exists, is unused, and links to the correct customer/booking. Already invoiced bars are considered allotted. Sources: packing-list.md line 5; withdrawal-reconciliation.md line 9; allotment.md line 15.
- Remote delivery.md lines 7–9 says use the oldest open booking per party, do not jump to a newer rate, minimize absolute aggregate actual-minus-booked weight within that constraint, then prefer smaller per-row gaps and lowest bar number. Packing sequence should be preserved where possible. The owner has made bar-number convenience secondary; do not infer that this cancels booking-price FIFO. Cross-customer optimization and tie-breaking remain open.
- The old system-design.md line 86 reportedly excludes bookings with blank MCX from allocation. This is inherited evidence requiring reconciliation with current full-price bookings; a full-price deal need not have an MCX field.
- Do not silently reshuffle committed allocations or reuse already allotted bars. Source: delivery.md line 7; allotment.md line 15.
- Guha reports a shared sheet mutex, re-read under lock, backup, exact-range writes, read-back verification, then unlock. Old writes avoid append/row insertion because a pending block exists below the data. This describes the existing integration, not an instruction to mutate it during discovery. Sources: core.md line 22; sheet-lock-usage.md.

### Variation accounting: unresolved formulas

- Both bots report netting all bar differences **per customer per delivery**, then pricing the net once, rather than pricing each peti separately. Source: delivery.md lines 20–21; booking.md line 31.
- Old written extra-weight rule: price net extra at delivery-day MCX plus premium; include it in invoice settlement, not a new peti booking.
- Old written shortfall rule: cash adjustment = (delivery-day rate − kg-weighted average booked rate) × short kg, with price increase producing a credit note and price decrease a debit note. Sources: delivery.md lines 20–21; booking.md line 28. The owner has confirmed pricing options/defaults but has not yet confirmed this detailed formula in the current conversation.
- **Reported arithmetic conflict:** live SD S=I×F and O=F×H×1.03 use the original booked rate; written variation rules reference delivery-day rates. These may represent different components, but must be reconciled before automating invoice totals. Tax, premium basis, rounding, full-price variation and credit/debit note treatment remain to be confirmed.

### Invoice, payment, DO and physical receipt

- Guha reports invoices/DOs are currently prepared externally by operations and received for reconciliation. Invoice numbers observed follow GST/26-27/NN, stored in SD R and SB P. A temporary invoice is mentioned in delivery.md line 11, but neither bot found a complete proforma generation specification.
- **Conflict superseded by owner:** core.md line 34 and do-invoice-release.md line 5 (24 November) forbid bot payment/credit checks. The requested delivery flow explicitly requires payment received before DO. Existing sheets reportedly have no dedicated proforma/payment stage fields. Payment verification source, responsible confirmer and authorization details remain open.
- Nala reports future-software.md lines 3–7 discusses verified payment evidence, no inference from invoice/sheet/DO, and holding until cleared or owner approval. This was future guidance, not evidence that payment verification is implemented.
- Existing DO controls: approved layout; recipient bars listed together; collector matches customer authority letter; no invented collector, signature or DO number; show only last four Aadhaar digits; selectable-text PDF; owner approval and checker PASS before external sending. Sources: do-invoice-release.md lines 3–15; core.md lines 30–33; checker.md line 7. These are reported existing operational controls, not new approvals requested from the owner in this interview.
- Both distinguish allocation, DO prepared, approved, sent, logistics released, and physically received. They report explicit "Physical delivery done" confirmation for identified deliveries as receipt evidence. DO, invoice, and challan dates may differ. Source: core.md line 41; delivery.md lines 3, 7, 11; do-invoice-release.md line 7.
- **Internal stale-status conflict:** booking.md line 7 reportedly marks SB R DELIVERED once bars appear in SD, despite other rules saying allocation/DO cannot prove receipt. Do not use that field alone to assert physical receipt. Who may confirm receipt and required supporting evidence still need definition.

### Shortfall ledger, corrections and duplicate handling

- **Conflict superseded by owner:** old delivery.md lines 20–21 offers carry-forward or pricing as equal choices; booking.md line 32 keeps carried shorts in the original booking as PARTIAL/pending kg. Owner now requires pricing by default and exceptional carry-forward outside booking.
- Silver Excess Weight is reportedly a read-only pivot of SD I grouped by name, not the required separate client weight ledger. Guha reports that separate ledger does not exist yet.
- Existing withdrawal-reconciliation.md line 5 says balances remain per legal company, with no cross-company merging/netting or unauthorized zeroing. The new ledger should preserve legal-entity identity; a shared nickname may represent different entities.
- Dedupe source messages and bar assignments; re-read before writes. Old rules mention WhatsApp message IDs and party/quantity/premium/day matching, plus webhook replay/already-replied handling. A matching composite is evidence to review, not proof that two genuinely distinct orders are duplicates. Sources: core.md line 22; booking.md line 3; ROUTINE-BRIEF.md R1/R4.
- Wrong booking serials are marked VOID with a reason, not deleted or reused. Source: booking.md line 33.
- Guha reports post-entry message edits require a new correction message, while deletes are flagged, not automatically cancelled. He flags stale booking.md line 3 as contradicting the newer core.md line 24 / ROUTINE-BRIEF.md E1–E6. This correction policy is secondary evidence pending owner confirmation for delivery.

### Follow-up clarifications from Guha, 18:13 IST

1. **FIFO is per party's booking serials/rates, not between all clients.** Guha cites core.md line 20 as an older owner-confirmed instruction from 23–24 November: consume that party's oldest open booking first; never jump to a newer booking at a different price. He found no mandatory cross-client FIFO. He cites delivery.md line 9 as already prioritizing weight variation over physical bar-number order. Consequently there is no established conflict between today's bar-selection priority and the older per-party booking-price FIFO. Cross-client allocation follows delivery/allotment instructions; an exact global optimization policy remains unspecified.
2. **External allocation files still unidentified.** Guha checked known rules, delivery-allocation-rules.md, sample format notes and live tab references. Neither "1 1 PD" nor "1 1 bars" was found. The owner must identify the intended allocation workbooks before schema integration.
3. **Shortfall settlement provenance and example.** Guha attributes the detailed shortfall price-difference rule to owner messages in LKS Delivery on 3 December 23:32, 4 December 07:03, 5 December 19:46/20:28, and 10 December 16:53, summarized in delivery.md lines 20–21. Codex has not directly read those messages. Fictional pre-tax example: 60 kg booked at INR 100,000/kg, 59.7 kg allocated, delivery-day rate INR 105,000/kg. Base for delivered metal = INR 5,970,000; shortfall price adjustment = (105,000 − 100,000) × 0.3 = INR 1,500 owed as a credit to the client. Economic net = INR 5,968,500, equivalent to the 60 kg original base less a 0.3 kg buyback at delivery-day rate. If the delivery rate were INR 95,000/kg instead, the adjustment would be INR 1,500 payable by the client. This is an explanatory historical-rule example, not an authorized invoice or confirmed current accounting specification. Exact presentation as invoice adjustment versus separate credit/debit note, applicable taxes and rounding remain unspecified.
4. **Payment confirmation remains a genuine gap.** Guha found no active bank-cleared payment verification procedure or authorized confirmer, because active old rules excluded bot payment checks. Existing PDF approval/checker controls do not establish cleared funds. Today's owner payment-before-DO requirement controls the new flow; its evidence and authority must be defined.
5. **Physical receipt:** remote do-invoice-release.md line 7 accepts explicit receipt confirmation clearly tied to identified deliveries, not inferred from allocation/DO. Identity/authority of confirmer and supporting evidence still need defining for implementation.
6. **Gold size:** 100 g is the current template, not an established restriction on permitted gold bar sizes. Do not hard-code it as a business rule without owner confirmation.

## Next business decisions and evidence needed

- Identify and inspect the owner's separate silver and gold allocation workbooks.
- Define the eligible client/booking pool, multi-customer optimization objective, and deterministic tie-breaks while preserving applicable booking-price links.
- Confirm current variation accounting, full-price/MCX treatment, invoice versus CN/DN presentation, tax and rounding.
- Payment verification method is now owner-confirmed: a user confirms receipt initially; bank API verification is planned for later. Define permitted confirmers and how confirmation maps to the relevant invoices/deliveries before DO release.
- Specify proforma/DO templates and identifiers and the new client weight ledger schema and clearing entries.
- Verify gold units, variable bar sizes, identifiers and booking/delivery links.
- Keep DO preparation/release and confirmed physical receipt distinguishable in storage and reporting.
