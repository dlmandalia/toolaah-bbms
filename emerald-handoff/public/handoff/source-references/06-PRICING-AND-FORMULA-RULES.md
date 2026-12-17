# Pricing and formula evidence

Package version: 1.3 · reconciled with supplied final v1.7 and latest human decisions.

Source read through connected Google Sheets on 7 November 2026. Exact source cells and formulas are preserved in references/workbook-formula-snapshot.json. Read ranges A1:AE5 on Gold Booking, Silver Booking, Purchase Gold and Purchase Silver. These are bounded samples, not a complete workbook audit. No source cells were changed.

## Shared calculation model

Normalize quantity to kg. Gold price basis is INR per 10g, so rate units = kg × 100. Silver price basis is INR per kg, so rate units = kg. Reference base rate = confirmed Reference Rate + signed premium. Pre-GST base value = base rate × rate units. GST = pre-GST value × configured GST fraction. Applicable TDS = pre-GST value × configured TDS fraction. Document payable = base + GST − TDS. This is a trade value, never an automatic money account balance.

Gold Booking F2 = E2+D2; I2 = F2*C2*103; J2 = (F2*C2*100)*0.1%; K2 = I2-J2. Gold 1kg at 143960 minus premium 1200 gives base rate 142760/10g, base 14276000, GST 428280, TDS 14276, final 14690004 INR. Silver Booking F2 = E2+D2; G2 = C2*30; M2 = F2*G2*1.03; N2 = (F2*G2)*0.1%; O2 = M2-N2. For 3 petis at 184591−2900, nominal 90kg; base 16352190, GST 490565.70, TDS 16352.19, final 16826403.51 INR.

## Outright sales and purchases

Confirmed conversation rule: quoted GST inclusive rate / (1+GST) gives base rate; no TDS on outright sales or purchases in the first implementation, as specified in final v1.7. Keep applicability configurable; it is not an unresolved purchase policy. At 3% divide by 1.03. Preserve inclusive amount and full calculation precision; proposed rounding is decimal HALF_UP to INR 0.01 at displayed line/tax totals, with any reconciliation adjustment visible. Accountant must approve final rounding and document reconciliation before production issue.

## Purchase spot formulas recovered

Purchase Gold F2 = spot rate + spot premium/discount. H2 = net spot × 32.12 × USD/INR /100. The resulting rate is INR per 10g. Add the entered duty rate on the same price basis, then GST. The workbook O2 selects (H+I)*1.03 for Spot, otherwise Reference Rate base *1.03. R2 = GST inclusive rate × kg ×100. The workbook S2 TDS formula references N (Reference Rate branch) even for Spot; do not reproduce that defect. The confirmed business correction is TDS on duty inclusive pre-GST spot base.

Purchase Silver F2 = spot rate + spot premium/discount. H2 = net spot ×5000×USD/INR /155.5174. Add entered duty per kg, then GST. R2 = GST inclusive rate ×kg. S/T sample cells are blank; apply the explicit later instruction that silver purchase TDS follows gold and is before GST. Thus for applicable spot purchases use (H+I)×kg×0.001; for applicable gold spot use (H+I)×kg×100×0.001. Spot duty is an entered amount per pricing unit in the workbook, not an assumed percentage.

The constants 32.12, 5000 and 155.5174 are observed workbook constants, not externally verified physical conversion standards. Do not silently replace with textbook constants. Store them in versioned formula profiles and reconcile representative worked examples with the accountant before enabling live spot issue. Bookings can be saved as formula review pending in the meantime.

## Scope of uncertainty and configuration

Reference-rate arithmetic and sale units are directly supported by observed formulas. The existing Spot gold TDS branch and blank silver TDS are deliberately superseded by the user's later instructions. Whether purchase spot premium is quoted per troy ounce or another external unit still needs explicit profile confirmation; labels must make the selected profile unit clear. Outright sales and purchases use no TDS in the first implementation; general accountant profile/rounding validation remains required. No spot limit orders, live market feeds or exchange executions are included.

Persist formulaProfileId/version, effective tax configuration, input rates, input quantity and computed breakdown on every issued document. Never recalculate historical PDFs after tax/profile changes. Test negative premium, missing rate, zero/negative base rejection, gold grams conversion, short/extra weight adjustment direction, partial carry and tax changes.

## Weight settlement calculations

Use signed kg positive when the party owes us, negative when we owe the party. Customer difference = actual−nominal. Supplier difference = nominal−actual. Source v1.7 expresses customer credit with the opposite sign: an imported +1kg customer credit means package −1kg (we owe customer); source −1kg means package +1kg. Preserve direction in words and transform imports rather than copying raw signs. Do not silently net companies or CUSTOMER/SUPPLIER accounts.

For an explicitly chosen treatment, signed difference = signed priced + signed carry. Priced/carry magnitudes must partition the known difference; reject invalid submitted choices, overlapping consumption and a nonpositive rate for a priced portion. NOT_CHOSEN is a valid unresolved state, not a malformed partition. A zero difference needs no treatment. Actual weight may remain unknown at nominal receipt; this is not a zero difference.

Receipt, known actual weight and explicit choice are all required before a final carry/price treatment posts. If actual weights or treatment arrive later, post once linked to the original receipt, without repeating nominal delivered quantity. Before receipt, retain projections only. Permit receipt and DO with an unresolved warning. A monetary document cannot present an unresolved priced adjustment as settled: show the omitted/unresolved component and readiness state explicitly, and follow cancellation/reissue if changing represented issued values.

Later pricing of existing carried weight is supported separately from applying it physically to a future trade. Allocate full/partial pricing to eligible open source entries at the dealer's confirmed rate; reduce the signed open balance toward zero. Preserve unpriced kg and prevent concurrent or repeated consumption. Settlement handling is CURRENT_INVOICE, MONEY_TO_RECEIVE_OR_REFUND or CARRY_MONEY_TO_NEXT_DEAL, with optional note and current/later document reference; these are instructions, not a payment, refund or maintained money balance. Actual settlement tax and rounding follow the approved accountant profile.

Support effective-dated opening movements and append-only corrections/reversals. Historical balances sum posted effective movements on or before the selected date; creation timestamps alone cannot determine historical balance. Reversal of consumed carry requires explicit dependency handling. Prior carry's physical application to a later booking/invoice remains gated until its entitlement and document policy is agreed; recording carry and pricing existing carry do not depend on that gate.
