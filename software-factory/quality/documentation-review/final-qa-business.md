# Final business QA — Q1–60 reconciliation

Date: 7 November 2026. Package baseline: 1.4. Scope: 01-BRD.md, 02-PRD.md, 06-PRICING-AND-FORMULA-RULES.md and 10-OPEN-DECISIONS-AND-GATES.md, plus the parent-requested `references/pricing-golden-fixtures.json`. This is specification QA, not a production implementation or live acceptance claim.

## Authority and method

Read the complete Q1–60 decision JSON as the latest confirmed source, the four owned documents, selected Emerald Contacts revision, project AGENTS/START-HERE/README/00/12, and documentation-and-adrs and grammar-check skills. Confirmed Q&A overrides contradictory historical screen behavior; approved navigation remains intact. No external research was necessary to record supplied business policy. Configured trade tax defaults are user-supplied values, not legal assertions.

Replaced superseded active claims in their original sections rather than appending a competing override. Historical evidence remains archived and labelled inactive. Preserved unrelated nominal receipt, source-linked later carry pricing, identity/concurrency and document-history requirements. Did not edit Word files, prototypes, screen documents, technical contracts or other agents' owned files.

## Reconciled coverage

| Decisions | Final treatment in owned documents |
|---|---|
| Q1 | Complete agreed phase one required; no smaller release or disabled-required-method substitute |
| Q2–6 | Original booking and confirmed history retained; outstanding-only cancellation; reverse-order dependency unwind; Tally accountant-confirmation hold before bar release; no automatic financial adjustment; separate buyback purchase |
| Q7–11 | Explicit same-company/metal full/partial sale-buyback offsets, both prices retained, Closed by offset, editable ordinary offset quantities, no stock/receipt/money effects; exceptional issued/confirmed edit SOP deferred |
| Q12–18 | All payment controls advisory, customer nickname editable INR 100000 default allowance, signed per-company manual balance aggregation, missing-as-zero, payments independent, no supplier allowance |
| Q19–30 | Explicit adjustment rate; delivery-only automatic same-company/relationship credit use; whole-shortage price OR carry; excess after credit mandatory priced; current/later placement; Weight pricing pending permits continuation; adjustment tax external |
| Q31–32 | Full precision, nearest whole INR, exact half toward zero, separate round-off |
| Q33–36 | Clean standard DO/PF templates; independent issuer/FY sequences and cancelled-number nonreuse; supplier/refinery/serial duplicate suspicion with recorded existing/distinct dealer resolution |
| Q37–42 | Fresh manual dated openings; no historical migration; multiple dealers/admin latest rules; full-business API keys with expiry/no expiry and revocation; security administration behind login |
| Q43–49 | Windows Server 2019 private VPS, backup restoration proof, advisory signed bill, Spot in both trade directions, historical issuer detail snapshots, local hashed-password reset without email |
| Q50–54 | Spot/premium USD/troy oz, premium before conversion, manual editable reusable FX, explicit manual duty units, supplied editable trade GST/TDS snapshots and external adjustment tax |
| Q55–60 | Same-VPS backups only, seven-day retention/status/cleanup; 15-minute RPO/4-hour RTO only where backup storage survives; HTTPS/domain later; multiple own issuers; manual backdated openings with entered-at/actor; final rules override conflicting form labels/controls |

Latest Contacts requirement is recorded: nickname → separate legal companies, required international phone (+ and 7–15 digits) per client company, shared numbers permitted, no sending integration. Package-local selected visual source and labelled historical source archive references replace older external-folder dependency claims.

G01–10 now each read DECISION RESOLVED. Their evidence columns are developer proof/configuration tasks, not unanswered business-policy gates. Actual formula execution, sample documents and restore results remain required implementation acceptance.

## Grammar, logic and flow review

Error summary: 0 outstanding material grammar errors, 0 outstanding material logical contradictions in the four owned documents, and 0 outstanding material flow issues found on the final targeted review. Earlier prose retained its structure; targeted fixes remove obsolete claims without rewriting unaffected sections.

Priority fixes applied:

- BRD operating model and PRD FR-01: single-user wording contradicted Q48–49. Replaced with administrator-created equal-access dealers and protected local password recovery.
- BRD BR27/PRD FR-12: known-shortfall approval logic contradicted Q12–18. Replaced with advisory payment/allowance behavior and precise signed aggregation.
- BRD BR29–32/PRD FR-13–14: mixed current shortage treatment and physical credit gate contradicted Q20–30. Replaced with all-or-nothing shortage, automatic delivery credit and mandatory excess pricing; preserved partial later pricing of existing carry.
- Pricing: decimal HALF_UP, paise rounding and missing Spot units contradicted Q31–32/Q50–53. Replaced with explicit units, unchanged workbook factors and exact whole-INR tie behavior.
- Former decision table: unanswered G01–10 language contradicted completed Q&A. Replaced with resolved decisions and concrete implementation evidence.
- Provenance: archive-excluded wording contradicted the final package. Replaced with included labelled inactive archive and selected Emerald visual source paths.

Tone and objective: business language leads with observable behavior, while formula units and implementation evidence remain explicit enough for the developer. No new discretionary business approval flow is introduced. Ordinary cancellation/accountant safeguards and deferred exceptional edits are distinguished.

## Checks performed

Added twelve machine-readable golden fixtures (three methods × two metals × SALE/PURCHASE), with exact Fraction rational intermediates, 90-significant-digit decimal approximations and absolute tolerance 1e-70. Final whole-INR values remain exact integer assertions. Verified every approximation against its rational within the stated tolerance. These support AT54–56 without claiming accountant/legal approval.

Passed a local precise-decimal verification of eight signed rounding boundary cases, including values immediately above/below the exact half, and the reference/Spot fixtures. Verified all 60 questions exist sequentially in the source JSON, all four owned documents carry version 1.4, all ten G-identifiers have resolved status and a targeted scan found none of the superseded single-user, half-up, shortfall-approval or physical-carry-gate claims.

Recomputed fixtures from documented inputs/factors:

- Gold Spot: ((4500+10) × 32.12 × 84 / 100 + 500) × 100 × 1.029 = INR 12572672.6832; final 12572673, round-off +0.3168.
- Silver Spot: ((35−0.5) × 5000 × 84 / 155.5174 + 1000) × 30 × 1.029 = INR 2907116.002055075509…; final 2907116, round-off −0.002055075509… .
- Silver Reference supplied sample: raw 16826403.51; final 16826404 and +0.49 round-off.
- Exact signed ties: +1000.50 → +1000; −1000.50 → −1000. Both signs' .49/.51 cases round to the nearest integer as specified.

These fixtures are verification examples, not new price/FX/duty defaults. Spreadsheet factors were preserved rather than replaced by external conversion constants.

## Remaining deployment inputs and proof

Populate actual issuer details/logos, manually entered opening records, private VPS access, first administrator/dealer credentials, named operations administrator and actual domain/DNS when supplied later. Record deployment/backup costs. Configure protected paths, HTTPS renewal, local reset procedure and key expiry choices. Demonstrate same-VPS database/document backup, seven-day cleanup/status and restoration within the retained-storage recovery scope. No cloud/off-server service is assumed.

Developers still need to implement and execute complete UI/API, concurrency, cancellation/offset, credit, formula, document-numbering/PDF, authentication and restore scenarios. This handoff does not claim those production results exist. Exceptional edits to issued/confirmed outcomes remain deferred to SOP by explicit user direction, not an unanswered question to reopen now.
