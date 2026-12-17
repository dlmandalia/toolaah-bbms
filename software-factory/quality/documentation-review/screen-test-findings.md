> Historical review through revision1.3. FinalQ1–Q60 reconciliation supersedes earlier open-gate/approval/weight rules. Read final-qa-business.md, final-qa-technical.md and final-qa-screens-tests.md for current changes.

# Independent screen and test documentation review

Review date: 7 November 2026. Mode: fresh-context document review; no conversation history or memory retrieved. No implementation or production test was executed. Findings are documentation gaps, not claims that the production application has these bugs.

## What this proposes

The factory package proposes a single-operator, API-first bullion application with seven source operational areas and 23 production screen contracts. Original bookings, dated fulfilment portions, nominal receipt, physical bars and weight postings remain separate; unknown money and unsettled weight are visible warnings while specific invariants still block unsafe actions. Production acceptance needs service/database evidence, browser accessibility/responsiveness, document inspection and recovery rehearsal.

## How the existing system works, per this document

There are two distinct demonstrations: the older React skins in `bbdm-prototype` and the factory's offline `screens/index.html`. Both use temporary illustrative state. The React payment screen computes due from billed minus received and its ledger deletes rows with a local undo snapshot; those behaviours cannot be promoted to authoritative business rules. The factory demo is explicitly narrower than production, especially for nominal-only reconciliation, supplier requests and later carry pricing. Responsive exploration offers two proposed visual directions; reading these files establishes no final user selection or responsive design approval.

## Findings

### ST-01 — Major — New receipt and net-carry invariants omitted from mandatory integration evidence

Evidence: `09-ACCEPTANCE-AND-TEST-PLAN.md:56–57` defines AT44 (cross-credential receipt identity) and AT45 (signed net carry capacity). Line 82 requires service/database integration evidence only for AT02–07, AT10–22 and AT28–43. Neither new case is in those mandatory ranges despite both protecting duplicate financial/quantity effects. `11-TRACEABILITY.md:22,26` maps them to weight posting/client receipt, which reinforces their significance.

Proposed correction: include AT44–45 explicitly in critical integration evidence and release traceability. Do not describe their existence as executed coverage.

Fixture: operator UI plus two distinct scoped API keys; original 10kg booking. Submit identified evidence E1 for 3kg, replay via other credentials/new transport keys, then conflict with E1/4kg; assert one 3kg event and conflict response. Submit explicit distinct E2/3kg and assert 6kg total. For carry, use one company/CUSTOMER account with +1kg and −1kg sources: pricing either source must fail at net zero. In a separate +2kg/−1kg account race two 0.75kg pricing attempts; assert at most 1kg total consumption, source links and correct net remainder. Repeat for SUPPLIER and opposite sign.

### ST-02 — Major — Delete/undo has no production action or policy mapping

Evidence: `bbdm-prototype/src/Ledgers.jsx:50–60,78` removes an arbitrary booking row (including done quantity) and restores a local snapshot. `design-exploration/create_design_package.py:78,140,155` preserves delete/undo, while explicitly requiring an agreed reversal policy for posted entries. Production `03-SCREEN-SPECIFICATION.md:31–34` specifies edit/select and cancelled states but no delete/undo action contract; `09` has document cancellation/reversal tests but no booking-delete eligibility test. Gate G09 in `10-OPEN-DECISIONS-AND-GATES.md` leaves pure commercial cancellation versus sell-back unresolved.

Proposed correction: state prominently that React deletion/undo is a demonstration and conveys no authority for deleting commercial/posted history. Map any production remove/cancel action to G09, distinguish pre-save cancellation from persisted commercial cancellation and document cancellation, and leave unresolved destructive behaviour disabled pending concrete policy. Do not invent undo duration, deletion eligibility, quantity restoration or sell-back consequences.

Fixtures: unsaved booking form cancel (no record created); persisted unused booking; selected/reserved booking; issued booking; partially received booking; booked line with carried-weight source dependencies. Before G09 closes, verify unresolved command is unavailable/rejected identically through UI/API and existing history/stock remains intact. After approval, replace placeholders with approved state-by-state expected results and reversals.

### ST-03 — Major — Manual balance rules need explicit conflicting-prototype warning and temporal tests

Evidence: `03:42`, `09:27` (AT17), `12:17`, BR25–26 and PRD FR11 correctly require an independent manual remaining observation. In contrast, `bbdm-prototype/src/Payments.jsx:15–20` increases received and derives displayed due from billed minus received; `bbdm-prototype/design-qa.md:25` records a payment reducing Pritam balance as a passed check. README only says cross-screen financial rules remain future work. `09` AT17 establishes independence but no named case covers replacing a manual observation while preserving historical display; PRD `02:149` requires it.

Proposed correction: add a concise authoritative conflict note wherever the React skin is handed to builders; its Balance Left arithmetic and settlement labels are illustrative and superseded. Add temporal/manual-observation tests rather than changing normative rules.

Fixture: synthetic customer A and supplier A with separate observations 700 effective/as-of 1 August, payment/receipt 500 on 2 August, replacement observation 200 on 3 August. Verify 2 August still displays 700 and the receipt once, 3 August displays 200 with provenance, unknown remains distinct from explicit zero, and settlement money instructions do not change either observation. Verify UI/API/date views and corrections retain prior values. If backdated recording requires separate effective-versus-recorded semantics beyond existing rules, obtain that policy rather than assume it.

### ST-04 — Major — Responsive proposals and actual approved baseline are not linked for the factory reader

Evidence: `03:7,17` defines a responsive reinterpretation and 44px controls; `12:9` sends builders only to the offline screen demo and original mockups. `design-exploration/design-review.html:1` offers Precision Ledger and Bullion Desk. Its generator `create_design_package.py:90,153,155` says these are proposals and requests selection before replacement; lines 102,106,146 specify tablet adaptation, keyboard-open/200% zoom and 48px targets. `bbdm-prototype/README.md:3` and `design-qa.md:6` use “board-approved” for the seven desktop references, which does not approve either responsive concept.

Proposed correction: add a design-evidence map identifying the approved desktop source, React implementation evidence, factory sample, and unselected responsive alternatives. Record a selected direction only from an explicit decision artifact; otherwise label it pending and preserve the proposed factory baseline. Resolve 44px versus proposed 48px through a documented design choice, not an assertion of prior user approval.

Fixture: once selected, test representative Gold/Silver/Delivery/Received & Due flows at 320/390, tablet portrait/landscape including 834/1194, and 1440; open the on-screen keyboard, apply 200% text zoom, preserve party/query/scroll context, and confirm visible Save/Cancel plus all seven navigation destinations. Current `09:70` has widths but does not expressly cover keyboard-open, zoom or context retention. These concept checks become binding only if adopted.

### ST-05 — Major — P0 signed-bill package gate has no explicit acceptance scenario

Evidence: `02-PRD.md:177–181` FR16 requires a signed bill assessed by the operator and blocks the logistics package when missing; filename alone is insufficient. `03:44` SCR18 lists attachment but not this package readiness distinction. `11:24` maps FR16 to AT28 plus upload suite; AT28 tests document-generation crash, not missing/incorrect/unassessed signed bill. `09:62` has generic upload security checks only.

Proposed correction: define the package-readiness indication/action on SCR18 and add a named FR16 scenario covering absence, assessment, upload failure, supersession and authorization. Do not add cryptographic signature requirements or automated signature recognition.

Fixture: valid issued DO and pro forma, missing external bill: package is incomplete while authorized existing documents remain discoverable. Upload `signed.pdf` without operator assessment: filename does not prove readiness. Failed upload never appears attached. Attach assessed correct bill to company/logistics group and verify readiness; attach wrong-group bill is rejected; supersede with history and verify old version marked. Test unauthorized download separately from successful authorized retrieval.

### ST-06 — Nit — Screen traceability underrepresents supplier request and API key screens

Evidence: `11:15` maps FR07 only to SCR12 even though production supplier request/receipt is SCR13 (`03:39`), and `11:25` maps FR17 only to SCR22,18 while credential create/show-once/revoke is SCR23 (`03:49`). Full parity spans the ordinary domain screens and must not be inferred from these two examples alone.

Proposed correction: include SCR13 under supplier intake/request coverage; add SCR23 or a clear cross-cutting “all ordinary domain actions; credential administration SCR23” annotation for API access. Add key lifecycle/security-suite links rather than rely on AT21/29/30 alone.

Fixture: scoped key runs supplier100/request50/files/receipt50 plus ordinary sale flow without UI, observes same state via UI, and is then revoked through controlled operator settings; all subsequent requests fail, secret never redisplays or enters history. This is a traceability correction, not a requirement to let domain keys administer keys.

## Read manifest and limitations

Read: test-scenarios SKILL.md; EGM comprehension agent instructions; all four target documents `03`, `09`, `11`, `12`; `00-SOURCE-AND-DECISIONS.md`; `10-OPEN-DECISIONS-AND-GATES.md`; `bbdm-prototype/README.md`, `design-qa.md`; complete Payments.jsx and Delivery.jsx; Ledger fixture/state/deletion/receipt/action portions of Ledgers.jsx; BRD/PRD business, workflow and acceptance sections (targeted follow-up searches verified exact relevant lines); `software-factory/screens/README.md`; `design-exploration/design-review.html` and relevant generated-document source passages in `create_design_package.py`. Enumerated design-exploration files but did not render PDF/image boards or execute their scripts. Long combined reads were output-truncated; only inspected passages are relied upon. No history/memory retrieval, no external sources, no real data, no application execution.

No Blocker found in the reviewed screen/test scope. Five Major gaps and one Nit are actionable. Report only; no source-document or application changes made. Business policy approval remains with its named owner.

## Resolution record

Status: resolved documentation gaps; business gates remain unresolved where stated. EGM resolve classification: ST-01 through ST-05 = PROPOSE FIX; ST-06 = PROPOSE FIX (small traceability repair worth applying). Six accepted fixes, zero contested/escalated/declined findings. Applied under the caller's stated advance user authorization, without reopening the approval gate. Changed production docs03,09,11,12 only; prototype unchanged. Added AT46–53 (eight cases; total53), including parent-requested document lineage, direction authorization and release decision cases. Corrected mandatory integration evidence to include AT44–48 and AT50–53; AT49 is browser/design evidence. G09/G10 and responsive selection remain explicit unresolved decisions rather than invented policy. Existing findings above preserve the pre-fix evidence and review manifest.

Technical coordination incorporated: document cancelledAt/replacesDocumentId/accountantCancellationReference; SALE deliveries:write and PURCHASE stock:write direction-aware receipt/reconciliation authorization; empty flat scope arrays defer to authenticated rules; G10 delivery-attributable shortfall rather than assuming company-wide DUE proves shortage.
