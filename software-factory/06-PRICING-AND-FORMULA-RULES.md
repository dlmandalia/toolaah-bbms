# Pricing and formula rules

Package version: 1.4 · 7 November 2026 · confirmed Q1–60 policy.

`references/handoff-qa-decisions.json` is the latest confirmed authority. Workbook evidence was read on 7 November 2026 from A1:AE5 on Gold Booking, Silver Booking, Purchase Gold and Purchase Silver. Exact cells/formulas remain in `references/workbook-formula-snapshot.json`. These bounded samples are not a complete workbook audit. No source cells were changed. Q46 and Q50–54 resolve both-direction Spot support, units and manual inputs; Q31–32 resolve rounding. Implementation must demonstrate these rules, rather than request new policy approval. Machine-readable [pricing golden fixtures](references/pricing-golden-fixtures.json) cover Spot/Reference/outright for both metals and SALE/PURCHASE, with exact rational intermediates, 90-significant-digit decimal approximations, explicit tolerance and whole-INR boundaries. Compare repeating silver results using the exact rational or stated absolute tolerance; do not compare a prematurely rounded display value.

## Units, configuration and historical snapshots

Normalize physical quantity to kg, preserving original entered units. Gold quoted rate basis is INR/10 g and rate units = kg × 100. Silver rate basis is INR/kg and rate units = kg; one peti = 30 kg nominal. Nominal quantity completes a booking; actual physical kg settles the difference separately.

Start trade GST at 3% and applicable TDS at 0.1% from supplied business configuration. Initial outright sales/purchases have no TDS. Applicability/rates remain editable with historical issue snapshots; these supplied defaults are not legal assertions. No live market/FX feed, exchange execution or limit order is included.

Persist formula profile/version, effective tax configuration, all input rates and units, nominal quantity, raw computed breakdown, rounded final amount and round-off on issue. Preserve issued snapshots/PDFs after settings change. Use precise decimal calculations and retain full calculation precision through the final rounding step; displayed approximations never become calculation inputs.

## Reference Rate — sales and purchases

Reference base rate = confirmed Reference Rate + signed premium/discount, both in INR per metal pricing unit. A pending Reference Rate can be saved but cannot issue a rate-dependent DO/pro forma. Partial rate fixing conserves the original commercial quantity and lineage.

Pre-GST value = base rate × rate units. GST = pre-GST value × GST fraction. Applicable TDS = pre-GST value × TDS fraction. Raw payable = value + GST − TDS. It is a trade/document value, never an automatic money account balance.

| Worked evidence | Base value INR | GST INR | TDS INR | Raw payable INR | Final INR | Round-off INR |
|---|---:|---:|---:|---:|---:|---:|
| Gold 1 kg, Reference 143960, premium −1200 INR/10 g | 14276000 | 428280 | 14276 | 14690004 | 14690004 | 0 |
| Silver 3 petis = 90 kg, Reference 184591, premium −2900 INR/kg | 16352190 | 490565.70 | 16352.19 | 16826403.51 | 16826404 | +0.49 |

Source formulas: Gold F2=E2+D2; I2=F2*C2*103; J2=(F2*C2*100)*0.1%; K2=I2−J2. Silver F2=E2+D2; G2=C2*30; M2=F2*G2*1.03; N2=(F2*G2)*0.1%; O2=M2−N2.

## Outright — sales and purchases

The entered agreed rate is GST inclusive. Base rate = inclusive rate / (1 + GST fraction); at 3%, divide by 1.03. Under the initial profile no TDS applies in either direction. Preserve inclusive rate and full derived precision. For example inclusive 103 INR per pricing unit at 3% gives base 100 and GST 3, payable 103 for one unit. Apply the shared final whole-INR rounding, without intermediate paise rounding.

## Spot — sales and purchases

Both gold and silver quotes and signed premium/discount are USD per troy ounce. Net spot = spot + signed premium, before conversion. Dealer enters USD/INR for each trade; reuse the last entered value as editable prefill, never as a live feed. Dealer enters duty in INR/10 g gold or INR/kg silver; it is an amount, not an assumed percentage.

Use the observed workbook constants unchanged in versioned profiles:

- Gold converted base INR/10 g = net spot USD/oz × 32.12 × USD/INR / 100.
- Silver converted base INR/kg = net spot USD/oz × 5000 × USD/INR / 155.5174.
- Duty-inclusive base rate = converted base + entered duty in the same pricing unit.
- Pre-GST value = duty-inclusive base rate × rate units; GST and applicable TDS both use this value. Raw payable = value + GST − TDS.

The constants 32.12, 5000 and 155.5174 are supplied workbook factors, not independently asserted physical conversion standards. Do not replace them with textbook factors. The purchase formula applies correspondingly to sales. Workbook gold TDS referenced the Reference branch even for Spot; that defect is superseded by the explicit duty-inclusive pre-GST TDS rule. Blank silver TDS source cells are superseded by the same supplied applicable TDS rule.

The following developer verification examples use explicit sample inputs, not new business defaults. Each applies to sale and purchase with GST 3%/TDS 0.1% enabled. Values with ellipses are display approximations of the expression; compute from the expression at full precision.

| Input/output | Gold | Silver |
|---|---:|---:|
| Nominal kg / rate units | 1 / 100 | 30 / 30 |
| Spot USD/oz | 4500 | 35 |
| Signed premium USD/oz | +10 | −0.5 |
| USD/INR | 84 | 84 |
| Duty INR per pricing unit | 500 | 1000 |
| Duty-inclusive base rate | 122183.408 | 94172.853970038079… |
| Pre-GST value INR | 12218340.8 | 2825185.619101142380… |
| GST INR | 366550.224 | 84755.568573034271… |
| TDS INR | 12218.3408 | 2825.185619101142… |
| Raw payable INR | 12572672.6832 | 2907116.002055075509… |
| Final payable INR | 12572673 | 2907116 |
| Round-off INR | +0.3168 | −0.002055075509… |

Gold calculation: ((4500+10)×32.12×84/100+500)×100×1.029 = 12572672.6832. Silver calculation: ((35−0.5)×5000×84/155.5174+1000)×30×1.029 = 2907116.002055075509… . These expected values were recomputed from the documented units and factors using precise decimal arithmetic.

## Whole-INR rounding

For any raw final money amount x, let a=abs(x), n=floor(a), f=a−n. Rounded magnitude is n+1 only when f>0.5; otherwise n. Restore the sign. Thus nearest whole INR with exact half ties toward zero is independent of sign. Round-off = rounded final − raw final. Keep the raw calculation and show round-off separately. Do not round intermediate base/tax values or each line before calculating the final document total.

| Raw INR | Final INR | Round-off INR |
|---:|---:|---:|
| 1000.49 | 1000 | −0.49 |
| 1000.50 | 1000 | −0.50 |
| 1000.51 | 1001 | +0.49 |
| −1000.49 | −1000 | +0.49 |
| −1000.50 | −1000 | +0.50 |
| −1000.51 | −1001 | −0.49 |

A display formatted to two decimals must not turn a raw value just above/below a half into an exact tie. Test the exact stored value. Adjustment amounts follow the same final rounding; adjustment tax remains external.

## Silver delivery/receipt settlement

Product signed kg: positive = party owes us, negative = we owe party. Customer difference = actual − nominal; supplier difference = nominal − actual. Show who owes whom in words. A manually entered opening balance must preserve direction; historical source customer-credit signs may be opposite and require translation when used as manual reference, never blind sign copying. No historical spreadsheet migration is included.

Keep CUSTOMER and SUPPLIER accounts distinct for each legal company, even under the same nickname. Do not net companies or relationship directions. Current shortage treatment is all-or-nothing: price the entire shortage at an explicit dealer-entered adjustment rate OR carry the entire shortage. Reject a part-price/part-carry current shortage. Retain the commercial booking quantity and original rate.

For extra physical delivery/receipt, automatically consume eligible outstanding carried credit owed to the receiving party in the same company/relationship. Credit use is at delivery settlement only, not in the next commercial booking. Price every remaining extra kg after credit; it cannot become a new freely chosen carry. Customer credit has negative product sign; supplier shortage obligation has positive product sign. Physical application moves the relevant open credit toward zero.

| Case, same company/relationship | Credit used kg | Credit left kg | New priced kg |
|---|---:|---:|---:|
| Old credit 1, nominal 30, actual 30.5 | 0.5 | 0.5 | 0 |
| Old credit 1, nominal 30, actual 31.5 | 1 | 0 | 0.5 |
| No credit, nominal 30, actual 31 | 0 | 0 | 1 |

Supplier extra receipt mirrors these magnitudes within its own account. Short customer delivery creates weight owed to customer if carried; short supplier receipt creates supplier obligation if carried. Automatically record source credit usage and remaining balance, preventing concurrent or repeated physical/priced consumption.

For priced shortage or mandatory priced excess, dealer chooses current pro forma or separate later settlement. Missing adjustment rate is Weight pricing pending; allow processing and visibly identify unresolved kg/amount. The original booking rate is never a substitute. App records the agreed adjustment amount only; accountant handles adjustment tax externally in Tally. Existing handling instructions CURRENT_INVOICE, MONEY_TO_RECEIVE_OR_REFUND and CARRY_MONEY_TO_NEXT_DEAL remain instructions, not payment/refund or money balance postings.

Known actual weight and confirmed receipt are required before effective weight posting. Drafts only project. Unknown actual is not zero; Not chosen remains visible without invented treatment. Later physical linking or rate/treatment entry resolves the original receipt once, never adds nominal completion again. Pending adjustment pricing must not be presented as a settled total, and does not block processing.

## Later pricing of existing carry and opening history

Full or partial later pricing of existing open carry remains supported, including agreed year-end residual settlement. For example price 0.4 kg from an existing 1 kg open source, leaving 0.6 kg. This is distinct from a new shortage's all-or-nothing treatment. Preserve source-entry allocations, explicit rate and document/settlement references. Bound pricing by both eligible source capacity and same-sign current net obligation. +1 kg and −1 kg leave no outstanding net weight to price. Serialize later pricing with physical credit use; neither can consume already-used kg.

Opening balances and corrections have chosen effective dates, including past dates, entered-at timestamps and actors. As-of balances sum posted effective movements through the business date. Keep append-only history and expose downstream consumption dependencies. Ordinary document cancellation retains history and accountant-confirmation safeguards. Exceptional edits affecting issued documents or confirmed delivery are intentionally deferred to later SOP; do not invent new approval policies or reopen that Q&A here.

Implementation evidence must cover both-direction formulas, negative premiums, explicit/missing FX or duty, invalid nonpositive bases, grams/kg conversion, configurable tax snapshots, exact rounding boundaries, current-shortage split rejection, automatic credit use, pending-rate continuation, cross-company/direction rejection, partial later carry pricing and repeat/concurrent safety.
