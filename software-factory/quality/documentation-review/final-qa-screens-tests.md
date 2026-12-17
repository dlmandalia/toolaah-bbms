# Final Q&A screen and acceptance reconciliation

Date: 7 November2026. Baseline: all decisions Q1–Q60 in `references/handoff-qa-decisions.json`. Status: active owned documents reconciled; specifications only, no backend acceptance executed.

## Resolution classification

All changes below are **PROPOSE FIX — applied** under the parent's explicit authorization. No settled business choice was escalated for another approval. No CONTEST or DECLINE items.

| Scope | Superseded active requirement removed | Current requirement and evidence |
|---|---|---|
| Access / SCR01–02,23 / AT50,52,59 | Single operator, no accounts, recovery token/email assumptions, direction-limited business keys | Admin plus multiple equal-access dealers; protected password hashes/local admin reset; no recovery email; all business operations default for keys, expiry or none/revoke; security administration login-only. Q39–42,48–49 |
| SCR16–17 / AT19–20,46,53–54 | Known-shortfall blocking and separate approval/version gate | Payment entirely advisory; signed customer-company balances summed per nickname, missing contributes0, default editable100000INR; supplier no allowance; no automatic manual-balance change. Q12–18 |
| SCR14–15 / AT08–09,13,34–40,45,55 | Part-price/part-carry shortage, future physical-credit policy gate, app adjustment tax, rate-required processing block | Shortage price-all/carry-all; same-company/relationship credit auto-absorbs extra physical weight at settlement; remaining extra mandatory priced, rate pending warns/continue; currentPF/later placement; adjustment tax external. Q19–30 |
| Calculation / AT25–27,42,56 | Unspecified final rounding or assumed missing spot units | WholeINR nearest, half ties towardzero, full precision/separate roundoff; spot USD/troyounce, premium before conversion, manual FX/duty units explicit. Q31–32,46,50–54 |
| Cancellation/offset / SCR05–08,19 / AT16,47,51,57 | G09 disabled ordinary cancellation, undefined future offset, retention of unissued selection user history | Outstanding cancellation, reverse pending dependency unwind, accountant cancellation wait where invoice exists, confirmed scope protected; explicit same-company/metal full/partial sale-buyback offset, editable with provenance, no physical/money effect. Exceptional issued/confirmed edit SOP deferred. Q2–11 |
| SCR18 / AT48 | Signed bill absence blocks logistics package | Pending warning, allow continue/attach later; preserve file assessment/security/history. Q45 |
| SCR18,23 / AT27,51,58 | Global document number uniqueness or single issuer assumptions | Independent own issuer/type/FY DO/PF sequences; cancelled numbers never reused; issuer details/logo changes only new snapshots. Q33–34,47,58 |
| Openings/recovery / SCR23 / AT39,41,60 | Historical migration/cutover rehearsal, managed/Linux assumption, independent-storage recovery claim | Fresh manual opening bookings/stock/balances with chosen past effective dates and separate entered-at actor; WindowsServer2019VPS, HTTPS domain later; same-VPS backup7days, limited recoverable-failure RPO15min/RTO4h targets, total VPS/storage loss not guaranteed recoverable. Q37–38,43–44,55–59 |
| Visual / SCR21 / AT49,61 | Earlier unselected responsive-concept status and generic contacts | Selected Emerald unified sage contract, preserved seven areas/nested trees,16 supporting screens as extensions; required company international phone, sharing allowed, no identity merging. Selected reference contract, Contacts revision and Q60 |

## Changed files and acceptance counts

Owned production sources changed: `03-SCREEN-SPECIFICATION.md`, `09-ACCEPTANCE-AND-TEST-PLAN.md`, `11-TRACEABILITY.md`, `12-FACTORY-START-PROMPT.md`. Replaced contradictory text/test expectations instead of appending override paragraphs. No prototype changes. Report is `quality/documentation-review/final-qa-screens-tests.md`.

AT01–AT53 IDs retained with current expected results. Added eight detailed golden cases AT54–AT61. **Final inventory61 unique AT IDs** (61 table rows; detailed golden headings repeat their table IDs intentionally). Traceability maps every FR01–24 to screens/ownership/current acceptance and includes Q&A source coverage. No test pass is claimed.

Golden fixture coverage: signed customer nickname balances120000−30000+missing0=90000; editable allowance; silver oldcredit1/actual30.5 leaves0.5 and actual31.5 prices0.5; mirrored supplier and cross-account rejection; wholeINR positive/negative tie cases; full/partial/editable offsets with no physical effect; outstanding cancellation; issuer/type/FY sequences; equal dealers/local reset/all-business keys; fresh dated openings/same-VPS restore limits; shared company phone identity.

## Verification and limits

Read full Q&A JSON Q1–Q60, emerald-reference/AGENTS.md, handoff/CONTACTS-REVISION.md, handoff/LATEST-DECISIONS.md and docs/REFERENCE-CONTRACT.md. LATEST-DECISIONS includes assertions described there as recalled from memory; this agent did not retrieve memory and relies on the supplied Q&A JSON for business authority. Read owned03/09/11/12; combined pre-edit output was partly truncated, but all active text was replaced and then loaded for targeted/count checks. Read the relevant test-scenarios and EGM resolution guidance earlier in this task; no additional history/memory or external retrieval.

Did not inspect the selected board image pixels in this pass, claim screenshot identity, change prototypes, run application/backend/PDF/restore tests, approve deployment, or re-audit technical contracts. Technical owner received the revised AT map and numerical fixtures for coordination. Parent owns remaining business documents/contracts coordination, package version/count propagation, selected-reference packaging and final archive/browser checks.

Targeted scans found no retained active single-user prohibition, payment approval block, future physical-credit gate or signed-bill block. Historical migration mentions now explicitly exclude it. Conflict-marker checks returned0 in all four owned files; inventory counting returned61 rows/61 unique IDs. Business policy is settled where Q&A answers it; actual implementation/configuration must still pass these cases before handover.

## Bounded business cross-review and grammar resolution

Read grammar-check skill and inspected current01/02/06/10 against owned03/09/11/12. Combined broad output was truncated; targeted searches/sections verified the relevant advisory payment, signed bill, credit, openings, accounts, own-issuer numbering, formulas and resolved-decision statements. This is a bounded contradiction check, not a complete independent review of those business documents or a runtime audit.

Findings/dispositions:

- **PROPOSE FIX — applied (logic/clarity):** SCR18 said generic rate-pending warnings allow continuation, potentially conflating adjustment-rate pending with an unfixed commercial Reference Rate. Clarified adjustment-rate-only continuation while unfixed commercial rate still blocks rate-dependent issue. This aligns BR10, FR15, 06 and AT02/37.
- **PROPOSE FIX — applied (policy clarity):** Factory prompt's generic instruction about missing formula evidence could imply reopening G01 despite complete units/constants/examples now supplied in06. Replaced it with explicit use/verification of those resolved examples. Added detailed AT26 gold/silver Spot golden computations for both directions; preserved the existing ID.
- **PROPOSE FIX — parent-owned suggestion:** PRD stakeholder row at reviewed line19 retained 'release approval' although FR12/BR27/G10 now say no separate payment approval. Reported the precise replacement suggestion ('advisory payment review') to parent; no business-source edit by this agent.
- **PROPOSE FIX — applied (grammar/flow):** Added missing spaces between quantities/units and prose; corrected fused labels such as wholeINR, SupplierDO, BookingFIFO, recordedlater, currentPF, ownissuer and WindowsServer. Clarified Windows Server2019 naming, target-time wording and table-cell spacing. No business calculation or ID changed.
- **No contradiction found within the bounded comparison:** signed bill pending advisory; payment warning/no approval; shortage all-priced/all-carried; extra credit automatically absorbed at delivery only; full/partial later carry pricing remains distinct; fresh manual openings/past effective dates; equal dealers/all-business keys; issuer/type/FY numbering; same-VPS-only recovery limits. FormerG01–10 decisions remain resolved; implementation/configuration evidence is still required.

Visual authority is limited honestly: approved seven primary structures plus selected Emerald style; all16 supporting workflows, including expanded own-issuer/account/backup settings, are implementation extensions rather than claims every control appeared in the original source board.

Final inventory remains **61 table AT IDs,61 unique**, with detailed golden AT26 plus AT54–61 repeating their stable IDs by design. No source/prototype/runtime test result is claimed. Technical contracts still editing at this review point; contract-final cross-check remains separate after their owner declares stable.

## Final implementation-slice and stable-contract cross-check

Read the rewritten08 in full and remapped every FR row in11 to its actual current slice title. Final sequence is T01 deployment/accounts; T02 issuers/nickname/API keys; T03 calculations; T04 bookings/fixing/opening bookings; T05 supplier/intake/opening stock; T06 selections/reservations; T07 manual money/allowance; T08 silver credit; T09 receipts/reconciliation; T10 documents/numbering; T11 signed bill/cancellation; T12 buyback/offset; T13 API/dashboard/mobile; T14 operational handover. No stale T15–T19 references remain in the four owned active documents. FR/SCR/AT IDs preserved.09 and12 contain no numbered T-slice references requiring remap.

Technical owner then declared final reference contracts stable. Parsed complete OpenAPI and inspected selected final operations/schemas plus relevant SQL fields/constraints. Verified createTradeOffset/editTradeOffset, getNicknameAllowance and editable PartyGroup path, createOpeningStock, getBackupStatus, resolvePendingWeightPrice, recordNominalReceipt/reconcileReceiptPhysical, ADMIN dealer account/reset and own-company administration. Actual password reset route is `/dealers/{id}/password-resets` (operation adminResetDealerPassword), not the shorthand `/dealers/admin-reset` in the coordination message. No active owned document contains that shorthand.

Current business-key extension is ALL_BUSINESS; public nominal/physical operations retain operatorSession/apiKey authentication, while settings/user/key administration uses ADMIN session. Added explicit administrator wording to SCR23/AT59. Document exposes ownCompanyId/financialYear/sequenceNumber plus cancellation/replacement fields; NominalReceiptInput still supports deliveryId/selectionScopes. Settlement includes creditUsedKg, creditEffectSignedKg, pricingPending, adjustmentAmount/roundOff, placement/tax handling. SQL sequence uniqueness is own_company_id/kind/financial_year and document uniqueness issuer-scoped; AT58 correctly permits repeated displayed text across issuers. Golden fixtures now name issuer I1 explicitly. Packaged design links in03 point inside design/emerald-reference rather than outside the ZIP.

No remaining concrete mismatch found in these selected paths/fields versus owned acceptance. Did not run the generator/validator, all API operations, SQL execution or backend tests; the technical owner's structural-pass statement is coordination evidence, not independently executed acceptance. Final acceptance inventory remains61 unique table IDs. Source writes stopped after remap and these bounded corrections.
