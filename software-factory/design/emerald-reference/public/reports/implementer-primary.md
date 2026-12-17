# Primary implementation report — C06 and C07

Owner: primary screen implementer. Files: src/PrimaryScreens.jsx, src/primary.css.

## C06 — Overview and Today

Implemented compact serif title rows, inline summary strips, selected deliveries table, stage shortcuts, paired supplier/customer trade tables, and payment-date money movement table. Original Overview.jsx and Today.jsx provided operational placement and illustrative fixtures. The accepted emerald-treasury-unified-sage.png provided warm paper, emerald typography, gold selected segments, sage group headers, fine green boundaries and density direction. Today includes a functional date selector and independent metal filters; dates without fixture entries show a clear empty state.

## C07 — Delivery, rates and money

Reference Rate Pending has party search, metal filtering, inline child bookings, reference-rate form, native validation and net-rate calculation. Delivery has stage/metal/search filters, expandable booking hierarchy, bar allocation and local stage progression, plus a receipts link. Creating a DO requires allocations for its selected bookings. Completion remains a named demo action with no email transmission.

Received & Due includes customer/supplier groups, search, settlement filters, explicit receipt/payment entry, history and separate manual remaining-balance editing. Recording a receipt updates the receipt total and history while preserving the manual remaining balance. Editing that balance preserves the receipts. Phase-one advisory behavior appears as compact contextual text. Local state remains mounted across route navigation; reload resets fixtures.

## Responsive treatment

Desktop tables use approximately 37px rows. At phone widths, labeled two-column booking cards replace table anatomy and use sage booking headers; forms wrap and actions retain meaningful text. Independent money-party rows become compact two-column facts. CSS is scoped to .p-* selectors.

## Evidence and limitations

An integrated production build passed after initial implementation (4579 modules). A second production build passed after phone-card label changes (4579 modules, 11.45 seconds). Small subsequent changes preserve mounted primary state, restore the separate original Overview fixture and add supporting document/settlement links; final integration build remains the parent check. Parent/tester should capture actual UI evidence at 390, 834 and 1440 and verify actions. No visual fidelity claim follows from compilation. These five operational pages are source-layout and Emerald design-system extensions: only the ledger has a high-fidelity accepted Emerald target, so no pixel-identical claim is made for the other screens.

Independent review: pending tester. No live backend, transmission or durable storage.


## C07 follow-up — receipt completion and shared date

Ready to Send Email now offers Record matched receipt and navigates to SCR-20. It does not mark a delivery completed; the Completed illustrative fixture remains independent. Today accepts the shell businessDate, uses its local default only when no businessDate is supplied, and has no duplicate in-page date input. PrimaryScreens accepts businessDate/onBusinessDateChange for shell integration.

Typography follows inherited Inter: desktop table body 14px, column headers 13px, labels 13px, helper copy 12px, section headings 23px and summary values 24px. Phone table body remains 14px and editable controls use 16px. Row padding keeps desktop tables compact. Browser/viewport review belongs to root/tester; no browser interactions were performed by this implementer.
Follow-up validation: integrated npm run build passed (4579 modules, 9.89 seconds) after the shared-date, receipt-routing and typography changes.

## C11 documentation follow-up

Created docs/HIGH-FIDELITY-SPEC.md from the actual App, UI, Ledger/data, primary, trade, fulfilment and support code and all three active stylesheets. It records accepted-board authority versus design extensions, exact palette/fonts/dimensions and layered CSS overrides, responsive breakpoints, control states, all 23 active route/action workflows, business gates and prototype limits. It explicitly records independent fixtures, no automatic email/document completion, advisory money, active manual-balance limitations and dormant alternative branches. Documentation only; no app source was changed for this task. Visual acceptance remains the independent tester's responsibility.
