> Historical review through revision1.3. FinalQ1–Q60 reconciliation supersedes earlier open-gate/approval/weight rules. Read final-qa-business.md, final-qa-technical.md and final-qa-screens-tests.md for current changes.

# Decision-governance review

Date: 7 November 2026. Skill: `<USER_HOME>/.codex/skills/documentation-and-adrs/SKILL.md` (read fully). Scope: decision status, closure evidence, provenance and approval claims. This is a delegated documentation review, not another full EGM pipeline or runtime acceptance.

## Result

The reviewed records distinguish confirmed business constraints, proposed engineering defaults, open business/deployment gates and illustrative implementations. No new business approval or gate closure is established by this report. Two precise documentation corrections were sent to the parent; the parent owns their edits. ADR-07 remains a snapshot review while technical edits may continue.

## Findings and dispositions

| ID | Severity | Evidence | Disposition and precise correction |
|---|---|---|---|
| GOV-01 | Major | `00-SOURCE-AND-DECISIONS.md`, Document and design authority: “numbered Markdown documents and generated API/database contracts define the build requirements” | PROPOSE FIX: distinguish numbered requirements as authority from contracts expressing them. Require conflicting contracts to be reconciled under the source precedence rather than imply equal independent authority. Parent confirmed it will correct this wording. |
| GOV-02 | Nit | `10-OPEN-DECISIONS-AND-GATES.md`, closure evidence: G10 row separated from the G01–G09 table by blank lines | PROPOSE FIX: remove intervening blank lines so G10 renders as a closure-evidence table row. Parent confirmed it will correct this. |
| GOV-03 | Nit | `00` says seven “board-approved” main layouts; README says approved operational layouts | CONTEST: initial concern was missing evidence in the supplied review set. Parent identified prior user chat “Review approved BBDM mockups” (01a1b549-068e-7071-ac73-e857d2b5d9ec, first turn) and local `bbdm-prototype/AGENTS.md`, BBDM design baseline. The local file explicitly records preservation of all seven board-approved layouts. That file was read; historical chat was not retrieved. Do not change approval status based on this review. |

## Governance checks

- `00` states precedence: latest confirmed human decisions, final v1.7, then compatible older sources. Historical scripts and archived provisions are reference evidence, not executable or active scope. Demo money arithmetic, receipt controls and Delete/Undo do not overwrite production rules.
- `07` labels every ADR PROPOSED ENGINEERING DEFAULT unless a business constraint is explicitly confirmed. Records contain context, decision, alternatives and consequences; the change process retains superseded history and calls for affected requirement/contract links. Recovery targets are explicitly proposed, with provider/cost/restore verification still required.
- `10` gives owners, interim treatment, concrete closure evidence and affected capability for G01–G10. It explicitly requires owner, decision date, evidence reference and acceptance result; a prototype result cannot close a gate. G10 preserves warning-only Unknown and mandatory explicit known-shortfall approval.
- README identifies a specification/prototype package, requires implementation acceptance and does not claim production software exists. Concepts/palettes remain proposals while seven operational layouts are baseline. The source archive is excluded from the standalone package and checksum provenance remains available.
- No gate was marked closed by these documents. This review does not independently prove historical human approval beyond the local decision record and parent-supplied citation; it does not claim tax, layout, hosting or recovery approval.

## Provenance verification

Read `references/source-provenance.json` fully. Independently computed the SHA-256 of the actual project-root historical ZIP and compared all five archived entries' byte lengths and SHA-256 values with the manifest. Archive and all five entries matched. Files checked: Bullion-Final-Specification.md, Bullion-Technical-Specification.md, finalize_document.py, update_v13.py and MANIFEST.json. Archives were opened for byte hashing only; no supplied script was executed. Matching hashes establish byte identity, not commercial approval or source correctness.

## Read manifest and limits

Full reads: documentation-and-adrs skill; `00-SOURCE-AND-DECISIONS.md` (dedicated reread after combined-output truncation); `10-OPEN-DECISIONS-AND-GATES.md` (dedicated reread); `README.md`; `07-ARCHITECTURE-DECISIONS.md`; `references/source-provenance.json`; `bbdm-prototype/AGENTS.md`.

This report wrote only `quality/documentation-review/decision-governance-review.md`. Parent-owned corrections were reported, not applied here. `07` may change after this read; final integration should recheck its proposal labels and G10 alignment. No conversation history or memory was retrieved. No application, contract execution, deployment, tax or recovery verification was performed.

## Integration follow-up

Parent reported completion of the authority wording and G10 table-spacing corrections. Subsequent text inspection confirmed `00` now distinguishes numbered requirements from generated contracts and `10` places G10 directly within the closure table. Technical ADR edits were declared stable and `07` was reread fully; its proposed/default labels, open policy treatment and supersession process remain intact. GOV-01 and GOV-02 are therefore resolved as documentation defects. GOV-03 remains contested with the local decision evidence stated above. No gate was closed.
