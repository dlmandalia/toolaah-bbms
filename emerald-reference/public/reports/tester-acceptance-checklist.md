# Independent acceptance checklist — C01

Reviewer: independent reference tester. Status: criteria recorded; implementation not yet reviewed.
Authority: `../docs/REFERENCE-CONTRACT.md`, accepted `../../design-exploration/assets/emerald-treasury-unified-sage.png`, and rebuild plan. UI/UX Pro Max was read as supporting accessibility/interaction guidance; its generic font-size/spacing defaults do not override the accepted visual.

## Comparison method and evidence limits

The accepted file is a 1536×1024 generated presentation board. Approximate app crops are phone x8–264/y154–789 (256×635), iPad x277–751/y154–789 (474×635), laptop x764–1529/y154–789 (765×635). The printed 390×844, 834×1194, and 1440×1024 labels do not describe native pixel exports. Their crop aspect ratios differ from their labeled devices. Therefore a native screenshot cannot be meaningfully judged with an unqualified pixel-difference score or a claim of identical geometry.

Use the correct app crop, exclude the board title/palette/device labels, normalize app width for side-by-side visual assessment, and record native viewport and screenshot path. Judge recognizable hierarchy, relative density, type character, material/color, anatomy and first-screen content. Record any scale/aspect compromise explicitly. No export-only CSS, screenshot interface, or changed navigation is admissible evidence. Build/overflow success does not prove visual fidelity. The 16 supporting routes have no accepted detailed source and can pass consistency/behavior checks only, not literal-source matching.

## Mandatory visual acceptance checks

- [ ] V01 Header/nav are deep tonal emerald with a thin brushed-gold boundary; avoid flat bright green.
- [ ] V02 Warm parchment main surface, soft paper depth, pale sage child headers and fine green grouping borders are visibly distinct.
- [ ] V03 BBDM and ledger/section headings are bold traditional serif; body/numbers are compact sans-serif. Reject generic all-sans typography or inflated type hierarchy.
- [ ] V04 Selected Gold, ledger navigation and delivery action have brushed-gold depth; Silver/unselected tabs are platinum/sage. Metal pills are small gold capsules.
- [ ] V05 No review toolbar, route IDs, developer badges, permanent policy banners or oversized metric cards in normal view.
- [ ] V06 Customers and Purchases segment uses low, close-fitting controls; search is a compact inset field with leading magnifier.
- [ ] V07 PRITAM BULLION expands inline, with the two G-1024/G-1025 booking groups visibly attached; no detached detail pane.
- [ ] V08 Booking status is a small right-aligned pill: Pending gold and Partially delivered mint; headings are sage, cards outlined green.
- [ ] V09 Core title, summary strip, controls and records have tight reference-like vertical rhythm. Reject generous SaaS padding that materially reduces visible records.
- [ ] V10 Default summaries read 20.500 kg / 2.000 kg / 18.500 kg; quantities use three decimals. Reference illustrative amounts are not proof of financial arithmetic.
- [ ] V11 Edit has pencil and green treatment; Delete has trash and vivid red treatment; Select delivery is gold. All are real operable controls.
- [ ] V12 Shared icons use one coherent regular vector family, scale and baseline alignment; no emoji or improvised text glyph substitutes.

## Icon anatomy inventory

| Region | Accepted visual role | Implementation expectation |
|---|---|---|
| Phone header | hamburger before BBDM; date calendar | Library List; CalendarBlank in compact outlined date control |
| Metal segments / ledger title | stacked bullion/layers | Stack, including gold/silver segments and title leading icon |
| Bottom nav | house, calendar, stack, truck, ellipsis | House / CalendarBlank / Stack / Truck / DotsThree; five visible labels; selected Ledger gold |
| Desktop nav | overview, today, ledgers, delivery, MCX, received | House / CalendarBlank / Stack / Truck / TrendUp / CurrencyInr; icons precede labels |
| Search | magnifying glass | MagnifyingGlass, left aligned inside search field |
| Parent rows | down/right caret | CaretDown expanded; CaretRight collapsed; state exposed |
| Phone facts | date, balance/scales, layers | CalendarBlank / Scales / Stack; concise date, kg and rate rows |
| Actions | pencil, trash | PencilSimple and Trash; green/red semantic outlines/text |
| Supporting flows | contextual envelope/check | Envelope / CheckCircle only where applicable, not injected into reference ledger |

Decorative icons with equivalent text must be hidden from accessibility tree. Icon controls need accessible names and expanded/selected state where applicable. Thin visual controls may use enlarged hit regions without increasing visible card padding. Compactness cannot excuse clipped labels or inaccessible controls.

## Three viewport gates

### Phone — native 390×844, compared to phone crop

- [ ] P01 BBDM/date share the top compact row, Gold Ledger sits immediately below; slim Gold/Silver full-width segment follows.
- [ ] P02 One combined three-column summary strip, customer/purchase segment and one search field precede company content.
- [ ] P03 Parent name, caret and Gold pill form one compact row; booked/delivered/pending facts remain concise beneath.
- [ ] P04 First child contains ID/status header, icon date+quantity, icon rate and Select delivery/Edit/Delete; second child appears before deep scrolling. DMR starts near the first-screen lower region when equivalent source density permits.
- [ ] P05 Exactly five bottom destinations span width with icons above small labels; Ledger gold. Content clears fixed nav; no desktop top-nav.
- [ ] P06 No horizontal clipping or page-wide overflow; visual density/type/spacing remains recognizably reference-led.

### iPad — native 834×1194, compared to iPad crop

- [ ] T01 Compact BBDM/date, serif ledger heading, full-width metal segments and combined summary strip preserve phone hierarchy without becoming laptop chrome.
- [ ] T02 Party name/metal and three summary facts align in one horizontal parent row.
- [ ] T03 Each expanded booking has ID/date/status in header; four concise facts in a row; gold delivery left and aligned Edit/Delete at right.
- [ ] T04 Both source booking cards and collapsed DMR/ANANT summaries occupy a compact ledger block; no wasted blank card expanses.
- [ ] T05 Five-item bottom nav remains visible and Ledger selected; no desktop full navigation bar or side rail.

### Laptop — native 1440×1024, compared to laptop crop

- [ ] L01 BBDM, bullion operations subtitle and date occupy compact emerald top bar; seven horizontal destinations below, Gold Ledger gold-selected.
- [ ] L02 Serif Customer Bookings heading and three small metrics align in one band, followed closely by segment/search controls.
- [ ] L03 Full comparison columns visible: party, booking count, booked/delivered/pending kg, rate, receivable, actions. Labels/values align without excessive gaps.
- [ ] L04 PRITAM children form a nested green-bordered two-row table with sage headings; parent DMR and ANANT remain visible.
- [ ] L05 Supplier-wise Gold Purchases section is visible in the first screen, directly beneath customers; Mandalia children and City Bullion are represented with compact matching hierarchy.
- [ ] L06 Customer and supplier search fields sit at the right of their relevant control/title region. No fixed mobile bottom nav.

## Review decision policy

Every chunk report must list native screenshots inspected, applicable criterion IDs, Pass/Fail/Not verified per criterion and actionable differences. P0 means unusable/blocked core task; P1 means conspicuous reference mismatch or missing required hierarchy/icon/anatomy; P2 means localized polish issue. A chunk cannot pass visual gate with unresolved P1 reference mismatches. Do not explain drift away as responsive improvement. No current implementation or interaction pass is asserted here.
