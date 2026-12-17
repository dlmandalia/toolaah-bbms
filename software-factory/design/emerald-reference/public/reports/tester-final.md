# Independent final tester report

Reviewer: reference_tester. Scope: independent local browser session at localhost:4175; real UI actions, read-only DOM measurements, normal-view screenshots, accepted reference image review. Local UI/UX Pro Max and browser-testing guidance used. No app source edited by tester.

## Verdict

**PASS for reference-led Gold Ledger anatomy/material system, sampled lifecycle interactions, and default-route responsive smoke after the fixes below.** No remaining observed P0/P1/P2 issue within this tested scope. This is not a claim of literal pixel identity, user visual approval, exhaustive business-rule verification, or production readiness.

The accepted generated board and fresh actual laptop/iPad/phone images were opened together for direct visual assessment. They preserve serif BBDM/section headings, ordinary dense sans labels/numbers, tonal emerald, parchment, gold/platinum controls, sage booking headers, green child boundaries, inline hierarchy, coherent real icons and green/red actions. Laptop retains both customer/supplier tables; touch uses summaries, compact inline cards and five destinations. No extra creation button or product footer remains. Relative texture/type/spacing proportions are reconstruction limits; generated crop aspect ratios are not native exports.

## Reproduced issues and verified fixes

| Issue found independently | Initial evidence | Retest |
|---|---|---|
| Duplicate global toast covered local Undo; immediate click did not restore in both metals | tester-undo-overlay.jpg; first action snapshots | PASS after duplicate global ledger notification removed: Gold17.5→20.5kg and pending15.5→18.5; Silver330→360kg on first immediate Undo click |
| Today date fill changed input but not label/content | Browser input2026-11-06 while label07Nov/content unchanged | PASS after onInput integration: label06Nov, zero metrics and empty fixture rows |
| SCR18 Document centre overflows at320 | scrollWidth338; disabled Issue live package button right337.31; tester-document-overflow.jpg | PASS after button wrapping: innerWidth320/scrollWidth320; tester-document-fixed.jpg |
| Desktop footer source deviation | Round3 image retained footer | PASS live DOM footer:false; fresh tester-final-laptop.jpg has no footer |

## Independent action results

- Gold customer search DMR filters company rows; clear restores. PRITAM collapse/expand works inline.
- G-1024 Edit changes142125→142126 and Save rate updates visible record; derived parent total switches to Review total instead of retaining stale illustrative amount.
- Gold delivery preparation1kg saves preparation while delivered summary remains2kg; preparing does not post receipt/delivery.
- Gold and Silver Delete update displayed quantities; immediate Undo restores after fix.
- Gold/Silver routing and customer/purchase segments operate. Silver shows360kg booked,0delivered,360pending; rates/kg; booked1peti=30kg nominal disclosure. The separate rate-pending queue is2bookings/60kg, not delivered quantity.
- More opens23 workflows; choose Reference Rate Pending navigates; browser Back returns previous Silver route/context.
- Primary pending-rate Save works on S-2106 and S-2107: queue2/60→1/30→0/0;180000reference−1500premium=178500net/kg.
- PRITAM Record Receipt100 adds history/reference TESTER-DEMO-100 and increases received by100; manual remaining73987.50 stays unchanged.
- Nominal receipt before physical details confirms once; late Reconcile matching whole bars disables itself and reports physical reconciliation linked to same receipt with nominal unchanged.
- KNOWN_SHORTFALL shows advisory shortage73987.50 and permits Continue to documents without optional review note.
- Today shared header date06Nov updates label and date-filtered empty state after fix.

## Route, width, fonts and console evidence

`evidence/tester-route-smoke.json` contains69 records: all23 known routes at320,834,1440 CSS pixels. Each stores viewport/document dimensions, font loading state, visible headings, visible inputs/selects/textareas/buttons, labels/names, types, values and required flags. All69 had document.fonts.status=loaded and rendered visible headings. Initially68/69 had no page-wide overflow; the one SCR18at320 failure was subsequently independently retested at320/320. Other routes were not rerun after that narrowly scoped wrapping fix.

All23 desktop full-page captures are `evidence/tester-SCR-01-laptop.jpg` through `tester-SCR-23-laptop.jpg`. Browser captured zero console warnings/errors in this test session. Default-route rendering/control inventory does not prove every conditional action or keyboard sequence.

Fresh final reference screenshots have actual decoded dimensions:

| File | CSS target | Actual JPEG |
|---|---|---|
| tester-final-laptop.jpg |1440×1024 |1424×1126 full page;16px scrollbar/content capture reduction |
| tester-final-ipad.jpg |834×1194 |834×1203 full page |
| tester-final-phone.jpg |390×844 |390×844 |

The final laptop DOM reported innerWidth1440/scrollWidth1440/scrollHeight1126 and no footer. Full-page evidence may extend beyond native height; fixed nav appears at original viewport boundary. Do not mislabel actual file size as viewport size. No capture stylesheet or DOM alteration was used. Temporary viewport override was reset before finishing.

## Boundaries

Only Gold Ledger has the accepted detailed Emerald image. Remaining16 supporting flows and other operational pages are design-system extensions; their source consistency/default control inventory was checked, not literal visual identity. No exhaustive screenshot-level review of every state, full contrast/keyboard audit, network/performance benchmark, durable backend/authentication, live trade, real payment or external file/message transmission was performed. Demo action results reset with refresh. Root owns build/tests/package checks.

Raw action summary: `evidence/tester-final-runtime.json`. Supplemental action captures: tester-silver-restored.jpg, tester-manual-balance.jpg, tester-nominal-reconcile.jpg, tester-today-filter.jpg. Earlier failure images/reports remain historical and are superseded only where this report records a direct successful retest.
