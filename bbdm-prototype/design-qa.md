# BBDM design QA

final result: passed

## Scope and evidence
All seven attached board-approved desktop mockups, preserved under evidence/references/, were compared with the matching browser-rendered captures in evidence/. Full-view paired comparison files are evidence/*-comparison.jpg. Focused dense-table comparison: evidence/focused-ledger.jpg. Reference screenshot sizes vary; paired images are uniformly scaled to equal 876px widths, preserving aspect ratio. Desktop CSS viewport: 1752 x 941; browser screenshot device density normalized by equal-width comparison. Mobile CSS viewport: 390 x 844. Browser chrome excluded. Screens captured in their default expanded states; MCX first editor open, ledger supplier receipt open.

## Comparison history and fixes
1. Initial full-screen comparison found undersized table typography, invisible white-on-white primary buttons in nested forms, missing delivery payment columns and text chevrons. Fixed shared typography, primary-button specificity, restored columns and checkboxes, used library chevrons. Re-captured all screens and inspected paired images and focused ledger region.
2. Mobile inspection found a 10px root overflow from delivery-stage cards. Changed the phone stage grid to one column. Post-fix browser DOM measured document width375 within viewport390.
3. Final Today comparison found a detail badge overlapping net cash movement. Changed that card to a two-row grid and re-captured Today.png and Today-comparison.jpg. No overlap remains.

## Required fidelity surfaces
- Typography: Arial fallback matches source proportions closely; navy hierarchy, bold party names and tabular monetary columns retained. Dense desktop table bodies20px, headers18px. Small native date/input rendering differs by browser.
- Spacing/layout: approved top navigation, summary rows, customer/supplier blocks, nested booking trees and action placement retained. Extra fixture silver rows make the supplier section lower than the abbreviated source. Narrow screens scroll tables inside their wrappers and stack cards.
- Colors/tokens: common navy, pale-blue table headers and borders, green actions, cream gold, blue silver, mint receipts and pink balances mapped through the shared stylesheet.
- Assets: no photographic/raster assets needed in these UI references. Phosphor library icons used consistently. Stacked bullion-mark approximation is a standard icon substitution, not custom SVG or CSS art.
- Copy/content: seven navigation labels and section meanings retained. Delivery and payments fixture totals corrected to internally sum; Gold rate units standardized /10g. MCX unsaved rate stays blank until saved, with preview shown in its editor.

## Browser interaction checks
- All seven main navigation buttons render; no console errors or warnings.
- Gold receipt save updates received/pending quantities and reports saved2kg.
- Customer search produces a no-match state.
- MCX181000 with premium-1500 previews/saves179500, retained across screen changes.
- Payment1000 reduces Pritam balance73987.50 to72987.50.
- Bar G00124 allocation saves and appears on booking.
- Silver booking dialog validates required fields and adds a demo booking to the session list.
- Semantic buttons, labels, aria-expanded tree controls and focus outlines inspected. Screen reader audit and exhaustive keyboard matrix not performed.

## Remaining polish and scope
P3: exact bullion icon silhouette, font optical weight, some card and row spacing, browser-native date display. Prototype fixture summary cards are illustrative and not a reconciled accounting model. Dashboard date selects review context only; fixture history does not dynamically change. Booking dialog entries are a separate demo list, not ledger postings. No backend, persistent storage, real DO generation, email delivery or Tally connection. These are implementation scope limits, not claims of live functionality.

## Implementation checklist
- [x] Seven screens share tokens/components and app shell.
- [x] Default and core interactive states render without console errors.
- [x] Visual fixes re-captured and compared.
- [x] Responsive root overflow repaired.
- [x] Build and four hosting packaging checks pass.

## Capture pixel sizes
- Delivery-Dashboard.png: 1752 x 941 pixels
- Gold-Ledger.png: 1736 x 1061 pixels
- MCX-Pending.png: 1752 x 941 pixels
- mobile.png: 375 x 1717 pixels
- overview.png: 1752 x 941 pixels
- Received-and-Due.png: 1736 x 1084 pixels
- Silver-Ledger.png: 1736 x 1292 pixels
- Today.png: 1736 x 1176 pixels
