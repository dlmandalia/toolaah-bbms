> Historical review through revision1.3. FinalQ1–Q60 reconciliation supersedes earlier open-gate/approval/weight rules. Read final-qa-business.md, final-qa-technical.md and final-qa-screens-tests.md for current changes.

# Business requirements review

Date: 7 November 2026. Targets: `01-BRD.md` and `02-PRD.md`, version 1.2 as read. Review type: independent fresh-context business review using EGM Design Critic, Zoom Out and feature-specification rubrics. This is a targeted review, not completion of the five-stage EGM pipeline or runtime acceptance. No conversation history, shared-chat page or memory was retrieved. At initial review only this report was written; subsequent authorized target edits are recorded in the resolution section below.

## Readiness judgment

The core operating model is understandable: one operator, shared API/UI rules, original commercial bookings, separate fulfilment portions and physical bars, explicit receipt, manual money observations and separate company/relationship weight obligations. The principal remaining weaknesses concern how readiness is decided and how business value will be demonstrated. No new unconditional implementation blocker was established. Existing feature-specific production gates remain real; this review does not close them.

Counts: 5 Major findings and 2 Nits. Severity means: Blocker prevents the affected intended operation from being specified safely; Major permits materially different implementations or leaves a required design-standard question unanswered; Nit is a bounded clarity/traceability correction.

## Findings

### BIZ-01 — Major — Release assessment has a required consequence but no authoritative business definition

Evidence: BRD BR 25–27, lines 127–131, makes remaining money manually entered and requires approval for a known shortfall. PRD FR-11, lines 147–149, preserves manual observations independently of receipt totals. FR-12, lines 153–155, then relies on a relevant assessment version and material-change re-review. Neither target states whether the dealer explicitly declares PAID/DUE/UNKNOWN, whether an observation concerns the party or this delivery, or which dated observation governs a package. Targeted supporting evidence in LLD line 209 binds approval to a money snapshot and refers to known DUE, but still supplies no business definition of that assessment. A positive party-wide remaining amount could refer to another booking and must not automatically prove this delivery has a shortfall; zero cannot automatically prove bank payment.

Proposed correction: specify the assessment as an explicit, provenance-bearing operational statement and identify its scope, source/time, relation to manual money observations and re-review triggers. Include examples for party debt on another booking, an old observation, partial payment on this delivery and Unknown. Preserve the established rule that Unknown adds a warning only. If these semantics are not established evidence, add a narrow decision gate rather than calculate an accounting balance or invent a threshold.

Cannot invent: who supplies the assessment, its commercial scope, freshness rule, and which changes invalidate it. Dealer owns these decisions. Supporting engineering defaults may implement a confirmed rule but cannot establish it.

### BIZ-02 — Major — All-P0 acceptance and feature-disabled release lack a shared release definition

Evidence: PRD line 83 says P0 is required for phase-one acceptance. FR-05 is P0 and includes purchase spot methods but its acceptance at line 113 gates unapproved methods. FR-20 is P0 cancellation/correction, while FR-03 line 99 and gate G09 leave pure commercial booking cancellation unresolved. PRD release lines 291–294 requires P0 acceptance while also allowing unverified pricing methods to stay disabled. Gate G01 similarly disables unapproved live issue and G09 disables an affected command. These statements can be reconciled, but do not say whether a core-only live release satisfies phase one or is a deliberately partial release.

Proposed correction: distinguish unconditional P0 invariants, capabilities tested in disabled/draft state pending approval, and live enablement criteria per affected feature. Add a release acceptance matrix keyed to G01–G09 and FR IDs showing what must work now, what can remain disabled, and whether the resulting release is partial or full. Separate ordinary document cancellation from the still-unknown commercial booking-cancellation command.

Cannot invent: permission to call a reduced enabled set full phase-one acceptance. The owner must accept any excluded P0 capability; documentation can expose that dependency without assigning approval.

### BIZ-03 — Major — Business outcomes are not measured by the proposed acceptance table

Evidence: BRD line 17 promises fast booking entry, visible pending work and company-wise weight differences. PRD lines 35–46 explicitly acknowledges no measured baseline and lists scenario correctness, concurrency, retry safety and a 360 px walkthrough. Those establish functionality and integrity, but do not show whether daily entry and reconciliation are easier than the current spreadsheet process. No frequency, timing method or owner is attached to a business outcome.

Proposed correction: add proposed business measures with definitions and collection methods: time to record a complete representative booking, time to identify all pending fixings/collections, and ability to reconcile opening weight plus movements to a dated closing balance with no unexplained difference in an agreed sample. Collect a baseline during a dealer walkthrough; link the measures to BRD objectives and retain engineering acceptance alongside them.

Cannot invent: current entry times, desired reduction, normal daily volumes or a target chosen on the dealer's behalf. Label unmeasured baselines and numeric targets as pending, with an owner and acceptance event.

### BIZ-04 — Major — Mandatory alternatives evaluation is absent

Evidence: neither target contains an alternatives section. BRD lines 11–23 and PRD lines 9–11 describe the chosen application and confirmed boundaries; PRD section 8 gives delivery stages rather than alternatives/trade-offs. The supplied feature-specification standard explicitly fails a proposal that gives one path without considering viable alternatives. The shared baseline proposes a modular monolith, but that is not a comparison of operational approaches.

Proposed correction: add a short decision table comparing continued controlled spreadsheets plus Tally, a Tally-centered operational extension, and the chosen dedicated operational application. Tie reasons to the actual needs: one authoritative record for concurrent API/UI operations, bar exclusivity, receipt provenance and company-specific weight history. Separate confirmed product constraints from an engineering recommendation. Record unsupported cost or capability claims as evidence needed, not facts. No wholesale product-scope reopening is needed.

Cannot invent: Tally integration capabilities, vendor pricing, actual implementation costs or a claim that the dealer explicitly rejected an option without evidence.

### BIZ-05 — Major — Known risks and gates are scattered without a business risk/mitigation view

Evidence: BRD line 247 and PRD lines 244–260 list unresolved matters, and PRD acceptance covers retry/concurrency/access risks extensively. The targets do not consolidate the operational failure outcomes, mitigations and residual risks. In particular, nominal-only receipt and Not chosen can permissibly remain unresolved (BRD BR 04/29; PRD FR-13/18/19), and external distribution is outside product control (PRD lines 77/187), so passing transactional integrity tests alone cannot prove that missing physical detail, unresolved obligations or a downloaded superseded document have been noticed and handled. This does not justify adding messaging or an extra approval gate.

Proposed correction: add a compact business risk table linking each risk to existing controls and acceptance evidence: duplicate allocation, stale approval, wrong legal company, unresolved physical/weight detail, inaccurate manual money, obsolete downloaded documents, and restore/cutover failure. For unresolved records, specify how current dashboards expose their age/source and how the dealer finds the outstanding work using existing views; agree any escalation policy separately. State that external copies/distribution cannot be revoked by the application and that stored version status remains authoritative.

Cannot invent: acceptable unresolved duration, escalation schedules, retention duration or third-party distribution assurances. Reference G07/G08 for recovery/cutover decisions and existing document cancellation controls.

### BIZ-06 — Nit — One value proposition implies the separately gated future carry application

Evidence: PRD line 67 says company-specific obligations remain visible through “later application and correction.” FR-14 lines 165–169 and G03 carefully separate confirmed later pricing of carry from physical/invoice application to a future trade, which remains gated.

Proposed correction: change the value proposition to “later pricing and correction; future physical/invoice application remains gated.” This avoids a summary promising more than the detailed requirement. No business decision is needed.

### BIZ-07 — Nit — Evidence references are not portable hyperlinks

Evidence: BRD line 253 refers to `research/provided-specifications` and `research/provided-source-review.json` without distinguishing their project-root location from the BRD folder. START-HERE explains that source evidence is outside the active implementation package and recommends handing over only the complete software-factory folder or its zip. PRD line 5 and shared authority also rely on that provenance. A recipient of only that folder cannot inspect external original evidence by following these references.

Proposed correction: make project-local references explicit relative links where available and state which evidence is excluded from the distributable package. Include a compact source manifest in the active package recording source filenames, dates, precedence, archive location and what remains unavailable to a package-only recipient. Keep raw historical instructions inactive. Do not silently copy originals into the active requirements path or claim the package contains excluded files.

Cannot invent: source checksums, source approval or completion of rendering checks not actually performed.

## Decisions already gated; do not reclassify as defects or silently resolve

G01 purchase spot units/constants/examples, G02 rounding and settlement tax, G03 future physical application of prior carry, G04 document layout/numbering, G05 physical bar uniqueness conventions, G06 access policy, G07 recovery/retention/hosting, G08 cutover and G09 commercial cancellation remain owner decisions. Ordinary Reference Rate work need not stop because an unrelated spot profile is gated. Supplier weight accounts, outright initial no-TDS, later pricing of existing carry, warning-only Unknown payment, and nominal receipt before bar detail are confirmed requirements and must not be reopened as missing policy.

## Read manifest and limits

All target and supplied context files were read fully, with numbered target output. Root `START-HERE.md` was used after confirming there is no `software-factory/START-HERE.md`.

- Plugin `<USER_HOME>/.codex/plugins/cache/egm/egm/0.1.1/docs/codex.md` — full.
- Same plugin `skills/egm-review/SKILL.md` — full; reread independently after initial combined output truncation.
- Same plugin `agents/design_critic.md` — full.
- Same plugin `agents/zoom_out.md` — full.
- Same plugin `resources/document_standards/feature-spec-standard.md` — full.
- Same plugin `resources/document_standards/zoom-out-standard.md` — full, added because the Zoom Out persona requires it.
- Workspace `software-factory/01-BRD.md` — full, lines 1–253; tail 160–253 reread separately.
- Workspace `software-factory/02-PRD.md` — full, lines 1–296 in a dedicated read.
- Workspace `software-factory/00-SOURCE-AND-DECISIONS.md` — full, including a separate complete reread.
- Workspace `software-factory/06-PRICING-AND-FORMULA-RULES.md` — full, lines 1–41.
- Workspace `software-factory/10-OPEN-DECISIONS-AND-GATES.md` — full, lines 1–29.
- Workspace `START-HERE.md` — full.
- Additional targeted text searches: `03-SCREEN-SPECIFICATION.md`, `04-HLD.md`, `05-LLD.md`, `contracts/entity-dictionary.md`, and package Markdown matches for release/assessment/alternative/gate language. These supporting files were searched, not audited fully. HLD line 113 and LLD line 209 informed BIZ-01. Broad search output was truncated; no clean cross-package claim is based on it.
- File inventory only: existing `bbdm-prototype` files. No new utility/module is proposed by this business review, so no equivalent-code reuse determination was made.

The report does not verify original mockup pixels, workbook formulas beyond the supplied evidence summary, external tax law, API contracts, SQL, implementation behavior, actual business baselines or the package's claim of full cross-document reconciliation. External URLs were not opened and historical conversation was not retrieved. Findings distinguish documentation corrections from business policies that require evidence.

## Resolution record

Status: documentation fixes applied under the caller's advance authorization; business acceptance remains pending where stated. This section records egm-resolve classification for full-file BRD/PRD resolution; no interactive gate was repeated because routine fixes were already authorized. The original findings above remain the dated pre-edit review evidence. This report serves as the owned annotated resolution artifact; the parent may consolidate it into the shared goldfish report.

| Finding | Classification | Applied correction | Residual decision |
|---|---|---|---|
| BIZ-01 Major | PROPOSE FIX | BRD BR27 and PRD FR-12 now expose the missing scope/source/freshness semantics, retain Unknown warning-only and point to parent-owned G10 | Dealer must supply the examples; automated classification is not approved by this edit |
| BIZ-02 Major | PROPOSE FIX | PRD 7.2 distinguishes safe disabled-state evidence from live P0 acceptance, requires declared limited-release exclusions, and separates document from commercial cancellation | Owner must accept any limited release; original gates remain open |
| BIZ-03 Major | PROPOSE FIX | BRD objectives and PRD 4 add proposed outcome definitions, baseline collection and acceptance ownership without invented targets | Dealer must agree sample, observed baseline and target |
| BIZ-04 Major | PROPOSE FIX | PRD alternatives table compares spreadsheets/Tally, Tally-centered extension and the dedicated operations application using confirmed boundaries; unknown capabilities/costs remain explicit | No new owner rejection or vendor-cost claim recorded |
| BIZ-05 Major | PROPOSE FIX | PRD business risk/control table makes residual unresolved-detail, manual-money, obsolete external copy and recovery risks visible and traces existing controls | No invented escalation period, retention or automatic treatment |
| BIZ-06 Nit | PROPOSE FIX | PRD value proposition now says later pricing/correction and explicitly gates future physical/invoice application | None |
| BIZ-07 Nit | PROPOSE FIX | BRD source references now link relative project-root evidence and explain package-only availability, linking active source-authority and parent-created source-provenance manifests | Original evidence remains outside standalone factory handoff |

Resolution totals: 7 accepted documentation fixes; 0 contested, 0 escalated, 0 declined. No original business-policy gate closed. Newly surfaced G10 is coordinated with the parent; outcome baselines/targets and limited-release acceptance remain explicit pending owner input. This is not a declaration of production readiness.

## Targeted grammar-check record

Skill read: `<USER_HOME>/.codex/skills/grammar-check/SKILL.md`. Objective: clear implementable business requirements for the dealer and a fresh implementation team. Both target files were checked for grammar, logical ambiguity and flow; corrections were limited to specific phrases and the findings above, not a wholesale rewrite.

Error summary: 5 wording/grammar patterns, 2 compressed traceability examples, and the 7 logical/flow findings classified above. The wording corrections were: BRD company wise → company-specific (objective and weight-account heading); automatic next day delivery → automatic next-day delivery (scope); customer only weight balance → customer-only weight balance (authority); same day receipts → same-day receipts (AC07); date selected delivery dashboard → date-selected delivery dashboard (AC11). PRD FR-19 now spells out purchase/request/receipt quantities with kg and spaces; AC03/AC05 traceability examples now separate labels and quantities with spaces. These changes prevent ambiguous grouping and improve readability without changing commercial rules.

Priority clarity changes: release assessment provenance/scope; full versus limited acceptance; confirmed pricing versus gated future physical application. Tone remains factual and operational. No promotional claims, measured improvement or unapproved business target was added.

Verification: targeted text checks confirm the inserted sections, retained FR IDs and acceptance headings, G10 references and corrected quantity example. No runtime test is appropriate to these Markdown-only edits. The parent owns package-wide versions, rendered bundles and cross-document synchronization.

