# Independent C02–C04 first-capture review

Decision: **FAIL — visual acceptance pending corrections and fresh evidence.** No browser interaction performed. Read-only source inspection supports diagnosis; source intentions do not substitute for screenshot evidence.

Evidence inspected: `evidence/C02-C04-laptop.png`, `evidence/C02-C04-ipad.png`, `evidence/C02-C04-phone.png`, and accepted `design-exploration/assets/emerald-treasury-unified-sage.png`. Decoded image sizes (System.Drawing): laptop **1440×1024**, iPad **834×1074**, phone **375×811**. The supplied phone/iPad files are not the required 390×844 / 834×1194 captures. This is a review-evidence failure, not proof the intended dimensions are broken.

Use the compressed-board caveat in tester-acceptance-checklist.md. Crop widths are normalized conceptually; no literal pixel identity is asserted.

## C02 — shell, typography, tokens: FAIL

| Criteria | Status | Finding |
|---|---|---|
| V01/V02/V04 | Pass, with limitation | Emerald depth, parchment, gold selected controls and sage child surfaces broadly establish accepted material family. Exact color/texture equality is not established. |
| V03/V09 | Fail P1 | Roboto Condensed makes labels, names, numbers and navigation visibly narrow/tall compared with the accepted ordinary dense sans. This is a conspicuous global typography difference, not resolved by matching serif headings. Reassess with a non-condensed body face and compare widths/weights directly. |
| V12/P01 | Fail P2 | Phone top-left icon is horizontal dots instead of accepted hamburger. Use List while retaining DotsThree for More. |
| P05 | Partial pass | Phone shows five bottom destinations with gold Ledger. Correct native phone screenshot still required. |
| T05 | Fail P1 | iPad screenshot has no bottom navigation at all. Current App renders it and CSS defines fixed bottom nav below1099; this discrepancy requires a stable recapture with viewport measured and computed nav visibility/rect recorded. Do not call it a passing artifact without evidence. |
| V05 | Partial | No review toolbar or large KPI cards. Desktop adds normal-view “Illustrative data / All workflows / Design & test reports” footer absent from source; report link is minor but not literal source identity. |

The serif headings are present and the palette is substantially closer than a generic SaaS shell. Those successes do not clear the global body-font mismatch or missing iPad navigation.

## C03 — desktop Gold Ledger: FAIL

| Criteria | Status | Finding |
|---|---|---|
| L01/L02 | Pass anatomy | Seven nav destinations; compact heading/three metric band; no mobile bottom nav. |
| L03/L04/L05 | Pass anatomy | Full customer comparison columns, inline PRITAM children, DMR/ANANT, supplier section, inline Mandalia children and City Bullion are visible together. |
| L06/V06 | Fail P1 | Customer search sits in middle of toolbar because extra Add booking control occupies right edge. Source search is right-aligned; source has no third toolbar action. Place creation entry where it does not change accepted controls/search composition. |
| V03/V09 | Fail P1 | Narrow condensed data/nav font materially changes accepted weight and column rhythm. At width-normalized comparison, text/header scale is also smaller than the source crop; the generated aspect discrepancy prevents claiming an exact target size, but does not excuse the visible type character mismatch. |
| V07/V08/V11/V12 | Pass visual anatomy | Inline green/sage child table, icons, gold metal tags, green Edit and red Delete match required anatomy. Operability not tested. |
| V10 | Pass values | 20.500 / 2.000 / 18.500 kg visible. |

## C04 — touch Gold Ledger: FAIL

| Criteria | Status | Finding |
|---|---|---|
| P02/T01/V06 | Fail P1 | Full-width Add booking row inserts a new visual band between search and parent, unlike source, displacing ledger content. Current source may already have changed its placement after capture; only fresh screenshot can clear. |
| P03 | Fail P1 | Expanded PRITAM parent omits its Booked/Delivered/Pending strip in phone image. Source emits these spans, but `.l-party:not(:first-child) .l-party-stat` also matches first party because a preceding `.l-columns` sibling exists. Target later parties explicitly rather than structural first-child. |
| P04/V08/V11 | Pass anatomy | Two inline cards, sage ID/status headers, date/scales/rate icons and delivery/edit/delete controls are present. Source first-screen balance still needs restoration after missing metrics/new row corrections. |
| T02/T03 | Pass anatomy | Tablet parent metrics, date in booking header, four facts and three aligned actions visible. |
| T04/V09 | Fail P1 | iPad ledger ends around y870 with a large blank lower area and no bottom nav; relative card/text proportions are much lighter/smaller in width-normalized comparison than accepted crop. Retake correct height first, then assess density against source instead of accepting empty space by default. |
| P06 | Not verified | Supplied phone is375 wide; no interaction/DOM overflow measurement performed by tester. Screenshot shows no obvious horizontal crop. |

## Required recapture gates

1. Correct phone375-vs390 and iPad1074-vs1194 evidence sizes; confirm CSS viewport, screenshot dimensions, loaded fonts, route and nav rect after layout settles.
2. Correct parent metric selector, phone hamburger and Add booking displacement.
3. Review body typography against accepted screenshot; condensed appearance remains P1.
4. Capture all three normal product views after fixes. Keep reports tied to filenames/version so stale captures cannot be described as current passes.

No P0 observed from still images. Interaction, keyboard/focus, actual financial rules, full23-route behavior and remaining16-flow consistency are **not verified** by this review.
