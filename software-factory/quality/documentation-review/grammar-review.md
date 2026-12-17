> Historical review through revision1.3. FinalQ1–Q60 reconciliation supersedes earlier open-gate/approval/weight rules. Read final-qa-business.md, final-qa-technical.md and final-qa-screens-tests.md for current changes.

# Grammar, logic and flow review

Date: 7 November 2026. Skill: `<USER_HOME>/.codex/skills/grammar-check/SKILL.md` (read fully). Objective: make the implementation handoff understandable to the dealer and a fresh implementation team while preserving confirmed commercial rules and explicit pending decisions. This is a targeted copyedit and logic review, not a whole-document rewrite or runtime acceptance.

## Error summary

This pass identified 10 grouped issues: 7 grammar/spacing issues, 2 logical clarity issues and 1 flow/redundancy issue. Earlier BRD/PRD corrections are recorded separately in `business-findings.md`; they are not counted again here. Counts group repeated instances of the same wording defect rather than imply every occurrence is a separate substantive problem.

## Fixes by category

### Grammar and spacing

1. **GRA-01 — Minor — 03, supplier request row and original-booking flow.** Examples such as “request50 leaves50”, “derived4kg” and “original10kg” run labels into quantities. Suggested fix: “request 50 kg leaves 50 kg”, “derived 4 kg” and “original 10 kg”. This preserves the arithmetic and makes the sequence readable. Reported suggestion only; file belongs to the screen owner.
2. **GRA-02 — Minor — 05, transaction envelope, entity examples, API status summary and completion safeguards.** Examples include “in100g”, “ten0.1kg”, “gives409”, “return503”, “minimum12-character”, “create/command201”, “document202”, “auth200”, “Limit1..100” and “from06”. Suggested fix: insert spaces between prose and values/codes, e.g. “gives 409”, “return 503”, “minimum 12-character”, “create/command 201”, “Limit 1..100” and “from 06”. Preserve literal code/schema identifiers and numeric precision. Technical files remain read-only in this pass; parent received the suggestion.
3. **GRA-03 — Minor — 07, ADR-009 Context.** “Spot input units, final rounding still need” omits a conjunction. Suggested fix: “Spot input units and final rounding still need”. This states clearly that both items need reconciliation. Parent notified.
4. **GRA-04 — Minor — 08, T03 Acceptance.** “table driven arithmetic” makes the relation awkward. Suggested fix: “arithmetic across a table of cases”. This avoids changing the verification requirement. Parent notified.
5. **GRA-05 — Minor — 09, AT49–50.** Examples include “booking10kg”, “at least44px”, “test834/1194”, “sale10kg”, “purchase100kg”, “supplier50kg” and “remains50kg”. Suggested fix: add spaces and units consistently, e.g. “booking 10 kg”, “at least 44 px”, “test 834/1194”, “sale 10 kg”, “purchase 100 kg”, “supplier 50 kg” and “remains 50 kg”. Suggested only; acceptance owner may apply after preserving test IDs and expected outcomes.
6. **GRA-06 — Minor — 11, section heading.** “Cross cutting boundaries” reads as an unfinished modifier. Suggested fix: “Shared controls and boundaries”. Parent notified; no requirement changes.
7. **GRA-07 — Minor — 12, Design safeguards.** “source-screen table in03” joins the preposition to the document reference. Suggested fix: “source-screen table in 03”. Parent notified.

### Logical clarity

8. **LOG-01 — Important — 09 AT52 and 12 closing safeguards.** Initial updated text assigned receipt/reconciliation access-scope decisions to G10, but G10 concerns release-assessment scope/freshness. G06 owns API access choices. Suggested correction: use G06 for receipt/reconciliation authorization and retain G10 for AT53 payment assessment. Reported immediately to parent. A subsequent read confirmed AT52 now cites G06 and 12 explicitly distinguishes G06 access from G10 release semantics. Resolved by parent; no approval or permission policy invented.
9. **LOG-02 — Important — 05, Explicit receipts and per-bar weight posting, opening paragraph.** “command identity comes from the authenticated principal, operation and Idempotency-Key” conflicts in plain reading with the permanent evidence identity described earlier and can mislead an implementer into tying receipt uniqueness to credentials. Suggested correction: “Transport replay identity comes from the authenticated principal, operation and Idempotency-Key; permanent receipt identity follows the evidence_key/evidence_payload_hash rules above.” The earlier permanent identity and pseudocode are already explicit; this is a clarifying replacement, not a proposed identity redesign. Parent notified; technical owner/parent applies and verifies.

### Flow

10. **FLO-01 — Minor — 07, ADR-011 Consequences.** “Restore must preserve deduplication and must preserve command identity and reconcile pending internal jobs” repeats “must preserve” unnecessarily. Suggested fix: “Restore must preserve deduplication and command identity and reconcile pending internal jobs.” It keeps every obligation. Suggested only.

## Priority fixes

First preserve the G06/G10 correction, then remove the ambiguous command-identity sentence, then separate prose from quantities/codes. These affect interpretation more than stylistic polishing. The remaining minor suggestions can be applied without rewriting sections or changing document IDs.

## Tone and objective alignment

The documents use factual operational language and distinguish proposals from implementation results. The existing headings/tables and numbered acceptance cases fit a handoff audience. Dense slash-separated implementation examples are acceptable where unambiguous; no broad simplification or stylistic rewrite is needed. No new numeric targets, tax rules, approvals, completion claims or runtime guarantees were introduced by this review.

## Actions and ownership

No further edits were needed to the files this pass could modify (`00`, `06`, `10`, README); parent had already corrected authority wording and G10 table formatting. Other files were reviewed read-only and suggestions sent to parent. Previous BRD/PRD targeted edits and EGM findings are documented in `business-findings.md`. This pass wrote only this report and appended verification status to `decision-governance-review.md`.

## Read manifest and verification limits

Full document reads across this delegation: `00-SOURCE-AND-DECISIONS.md`, `01-BRD.md`, `02-PRD.md`, `03-SCREEN-SPECIFICATION.md`, `04-HLD.md`, `05-LLD.md`, `06-PRICING-AND-FORMULA-RULES.md`, `07-ARCHITECTURE-DECISIONS.md`, `08-IMPLEMENTATION-PLAN.md`, `09-ACCEPTANCE-AND-TEST-PLAN.md`, `10-OPEN-DECISIONS-AND-GATES.md`, `11-TRACEABILITY.md`, `12-FACTORY-START-PROMPT.md`, README. Repeated/truncated combined output was completed by dedicated or section reads: 03 tail, 04 trust/weight tail, 05 first135/rest, 07 dedicated reread, 09 dedicated full read, 00/10 dedicated full reads. Exact text searches checked current gate references and grouped wording examples after parent integration. Version headers were being synchronized to 1.3 by the parent; this pass did not edit versions.

Technical files 04/05/07/08 were included only after the parent declared technical edits stable. This review does not inspect source code, run the database/API or certify application correctness. Text suggestions may be integrated after this report; the parent must record their final disposition in the consolidated resolution ledger.
