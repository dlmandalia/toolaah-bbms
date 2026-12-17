> Historical review through revision1.3. FinalQ1–Q60 reconciliation supersedes earlier open-gate/approval/weight rules. Read final-qa-business.md, final-qa-technical.md and final-qa-screens-tests.md for current changes.

# Targeted EGM technical readiness findings

Date: 7 November 2026. Independent fresh-context review; no conversation history or memory retrieved. Scope: proposed architecture, implementation sequence and generated reference contracts. This is not a runtime audit and does not treat explicitly unimplemented production work as drift. Findings concern contradictions or missing instructions in the proposed build contract.

Initial verdict: implementation-ready execution was not yet established. No Blocker was asserted as deployed-code drift. Six Major findings and one Nit below preserve the original review; the resolution ledger records the authorized subsequent changes.

## TECH-01 — Major: no exact implementation file boundary

Evidence: `08-IMPLEMENTATION-PLAN.md:13-135` specifies T01–T19 as feature summaries. T01 line 15 leaves repository layout and framework/runtime choices to kickoff. There is no Create/Modify/Delete path list for any slice. `07-ARCHITECTURE-DECISIONS.md` ADR-001 fixes TypeScript/PostgreSQL but leaves framework/runtime versions open. The implementation-readiness standard explicitly requires exact repository-relative file paths and zero independent architectural choices.

Impact: a fresh implementation agent cannot construct an enforceable write allowlist or know which framework-specific files to create. This is one package-level finding, not a finding for each proposed absent file.

Correction: add a kickoff engineering decision checkpoint that freezes runtime/framework/library versions, repository layout and test commands. Before declaring each slice implementation-ready, attach its exact Create/Modify/Delete paths, service/schema changes and named verification cases. Record remaining unspecified slices as planning-level, rather than ready for unrestricted execution. This is engineering work, not a request to invent business policy.

## TECH-02 — Major: T15 acceptance depends on downstream T16

Evidence: `08-IMPLEMENTATION-PLAN.md:97-105`: T15 acceptance demands a complete booking-to-confirmed-delivery API scenario; T16 implements client confirmation and explicitly depends on T15. The stable, testable slice requirement cannot be satisfied by that order.

Impact: T15 cannot pass its own exit criteria without implementing its dependent slice early or approving an unpassed checkpoint.

Correction: keep API foundations/scopes/idempotency in T15, constrain its exit test to operations implemented through T14, and put the full booking-to-confirmed-delivery parity test in T16. Alternatively split API foundations before T16 and final parity after T16, with explicit task IDs/dependencies.

## TECH-03 — Major: document issue shortfall gate is inconsistent

Evidence: `02-PRD.md:175` explicitly includes required known-shortfall approval in bar-specific document issue acceptance. `05-LLD.md:133` enumerates document-request guards without payment/approval; lines 211 onward describe that check at release readiness. `08-IMPLEMENTATION-PLAN.md:81` T12 depends on T03/T09/T10, omitting T11 approval. `contracts/build_contracts.py:161` document request description similarly omits the gate.

Impact: the implementing engineer must choose whether to issue a DO for a known DUE snapshot without dealer approval. Both readings are supported by current documents.

Correction: reconcile to the PRD by explicitly checking the current known-DUE snapshot and valid dealer decision before document issue, adding T11 to T12 dependencies, documenting the gate on requestDocument, and testing DUE with missing/stale approval versus UNKNOWN warning-only. If the intended business policy is release-only, obtain that decision and amend FR-15 instead; do not silently weaken it. No signed-bill prerequisite should be introduced for DO issuance, since the bill follows the documents.

## TECH-04 — Major: document response cannot expose required replacement history

Evidence: `02-PRD.md:205-207` requires cancellation time and replacement links readable through API/UI. `contracts/schema.sql` document stores `replaces_document_id` but has no document-cancelled timestamp. `contracts/build_contracts.py:108` accepts `DocumentRequest.replacesDocumentId`, yet its generated Document response excludes it; `contracts/openapi.json:18228` confirms the omission and `additionalProperties:false`. The response only includes `accountantCancelledAt`, which is a different event and may be null when no invoice exists.

Impact: API clients cannot reliably navigate the replacement chain or display actual cancellation time from the document resource. Generic audit history is not a substitute for the stated resource contract.

Correction: add immutable `cancelled_at` on completed cancellation, expose nullable `cancelledAt` and `replacesDocumentId` in Document, and provide a discoverable reverse replacement lookup (for example a `replacesDocumentId` list filter). Expose retained accountant cancellation reference as well. Change the generator first and regenerate SQL/dictionary/OpenAPI together; verify chain retrieval with and without a Tally invoice.

## TECH-05 — Major: receipt authorization changes with transport route

Evidence: generator `contracts/build_contracts.py:140-146` derives scope from the route prefix. Result: POST `/intakes/{id}/receipts` requires `stock:write`; POST `/deliveries/{id}/receipts` requires `deliveries:write`; POST `/bookings/{id}/nominal-receipts` requires only `bookings:write` for either direction; POST `/receipts/{id}/physical-reconciliations` requires only `deliveries:write` even for supplier stock. `05-LLD.md` authentication section requires module read/write authorization and referenced-resource checks, but does not reconcile these distinct ordinary paths.

Impact: an implementer following OpenAPI can authorize incoming goods receipt through a booking-only key, or reject a stock-authorized supplier client when it later reconciles those same received goods. Scope semantics are not invariant across the supported nominal/physical paths.

Correction: document and encode source-aware authorization. A nominal receipt or reconciliation of PURCHASE scope must require stock:write; SALE scope must require deliveries:write, alongside referenced resource access. Mark the direction-dependent rule explicitly in the operation contract instead of treating a flat route-prefix scope as complete. Add denied/allowed fixtures for each direction through both nominal and physical paths. Keep receipts:correct as the dedicated correction decision scope.

## TECH-06 — Major: nominal sales receipt cannot explicitly select a dated portion

Evidence: `05-LLD.md:121` requires identifiable booking/delivery context and reconciles outstanding selected portions to the nominal receipt. `contracts/build_contracts.py:113` NominalReceiptInput contains booking-level quantity, evidence strings and supplierPortionId, but no deliveryId or selection IDs. `contracts/openapi.json:19001` confirms `additionalProperties:false`. Supplier receipts can identify their requested portion explicitly; sales cannot. BookingHistory at generator line 116 returns receipts and delivery portions but no typed relationship binding a nominal-only receipt item to its selected portion.

Impact: if one booking has two outstanding dated sales portions, the client cannot provide the authoritative portion IDs needed to consume one selected scope. Parsing opaque evidenceScopeReference or arbitrarily choosing portions would contradict the structured-data and no-guessing rules; rejecting every such case prevents the stated identified-portion workflow.

Correction: define typed sales nominal scope in the input (deliveryId and identified selection/nominal shares), persist its explicit relationship to the original receipt items, and return that relationship in history. Validate same booking/company, conservation and remaining selected capacity under the existing locks. Document the separate unselected booking-level path. Ensure later physical reconciliation preserves that portion binding and creates zero extra nominal effect. The required schema bridge and its invariants must be decided before implementation, rather than delegated to evidence-text interpretation.

## TECH-07 — Nit: ETag response contract is missing

Evidence: `05-LLD.md` API section says to emit ETag and use quoted If-Match versions. The generated OpenAPI requires If-Match on applicable mutations (`contracts/build_contracts.py:130-131`) but its response builder at lines 136 onward declares no response headers, and `contracts/openapi.json` contains no ETag definition.

Correction: declare the ETag response header and its quoted positive-version representation on versioned resource responses, and specify the parent aggregate when nested commands use a different resource's version. Add a header assertion to contract verification. The body version provides a workaround, so this is not a blocking design failure.

## Generator consistency and limitations

The SQL, dictionary and OpenAPI are produced by one standard-library generator. The discrepancies above are present in its definitions, so editing only generated output would be overwritten. The existing structural validator checks references, evidence identity, FIFO timestamp and carry-pricing descriptions; it does not check the cross-document gates, path-dependent permissions, replacement read fields or phase dependency acceptance. No SQL execution, backend compilation, runtime tests, regeneration or source mutation was performed for this review.

G01–G09 are acknowledged feature/deployment decisions. Their mere existence is not unexpected implementation drift. In particular, G03 physical carry application remains gated while later monetary carry pricing is supported. This review does not reopen that distinction or assert unknown operating policies.

## Read manifest

Plugin guidance/personas/standard read from `<USER_HOME>/.codex/plugins/cache/egm/egm/0.1.1/`:

- `docs/codex.md`
- `skills/egm-review/SKILL.md` (targeted readiness scope; full five-stage pipeline not invoked)
- `agents/implementation_readiness.md`
- `agents/codebase_details.md`
- `resources/document_standards/implementation-readiness-standard.md`

Selected workspace reading, under `software-factory/`:

- `00-SOURCE-AND-DECISIONS.md`
- `02-PRD.md`
- `04-HLD.md`
- `05-LLD.md`
- `07-ARCHITECTURE-DECISIONS.md`
- `08-IMPLEMENTATION-PLAN.md`
- `10-OPEN-DECISIONS-AND-GATES.md`
- `contracts/build_contracts.py`
- `contracts/validate_contracts.py`
- `contracts/schema.sql`
- `contracts/entity-dictionary.md` (dictionary structure and relevant entity sections)
- `contracts/openapi.json` (parsed complete JSON; inspected operation scope inventory and relevant input/output schemas)

Initial review wrote only this report. After it was saved, the caller authorized a separate remediation pass using egm-resolve and documentation-and-adrs guidance; the ledger below records those target edits. No memory/history retrieval was performed.


## Authorized resolution ledger

The caller supplied advance authorization for supported engineering/documentation corrections and explicitly approved typed optional nominal sales portion linkage. No additional approval was inferred from elapsed time. Business G10 remains dealer-owned; its policy was not invented here.

| Finding | Disposition | Concrete resolution |
|---|---|---|
| TECH-01 | PROPOSE FIX — applied | Added engineering kickoff deliverable and per-slice path/test freeze before parallel code work. Unspecified slices remain planning-level; framework selection is still a kickoff engineering decision. |
| TECH-02 | PROPOSE FIX — applied | T15 acceptance now covers implemented operations through T14; T16 owns full booking-to-confirmed-delivery parity. |
| TECH-03 | PROPOSE FIX — applied with G10 preserved | Added T11 dependency to T12 and aligned HLD/LLD/document operation with FR-15. A company-wide DUE observation alone does not establish a delivery shortfall; assessment attribution/freshness remains G10. |
| TECH-04 | PROPOSE FIX — applied | Added document cancelled_at; Document returns cancelledAt/replacesDocumentId/accountantCancellationReference; replacement list filter added. |
| TECH-05 | PROPOSE FIX — applied | Nominal receipt/reconciliation contracts explicitly select deliveries:write for authoritative SALE sources and stock:write for PURCHASE sources, plus referenced resource access. |
| TECH-06 | PROPOSE FIX — applied | Added optional deliveryId + selectionScopes, NominalSelectionScope schema and receipt_item_selection bridge. LLD defines conservation, selected/unselected capacity, signed reversals, evidence hashing and preservation during physical reconciliation. No mandatory bar or DO prerequisite was introduced. |
| TECH-07 | PROPOSE FIX — applied | Added quoted-version ETag response header contract. |

Additional snapshot clarification: LLD now explicitly preserves settlement adjustment rate/basis, money-handling/document-placement instructions, note and manual assessment/decision references, with unresolved amounts labelled.

Changed targets: 04-HLD.md, 05-LLD.md, 07-ARCHITECTURE-DECISIONS.md, 08-IMPLEMENTATION-PLAN.md, contracts/build_contracts.py, contracts/validate_contracts.py, and generated contracts/schema.sql, contracts/entity-dictionary.md, contracts/openapi.json. Other agents' files were not edited.

Verification: generator completed with **39 tables, 110 schemas, 103 API operations**. Structural contract verification passed, including added assertions for the metadata, typed portion mapping, conditional scope rules and ETag header. Regenerating a second time produced identical SHA-256 hashes for all three generated contract files. This proves deterministic reference output and structural consistency only; it does not execute PostgreSQL or a backend. No production implementation is claimed.

Remaining: the kickoff deliverable and affected business gates must still be completed before the corresponding implementation/live features. Seven supported technical findings were addressed; zero contested, escalated or declined. The original line citations above identify the reviewed baseline and naturally moved during remediation.
