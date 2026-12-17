# Allocation training interview scope

Requested by Dipen on 15 December 2026. Submitted to Guha in Grok Bot at approximately 13:41 IST. This is the checklist used to request a reproducible training procedure; it is not an approved database implementation.

## Interview constraints

Reply in the current Grok chat only. Read existing evidence. No changes to rules, sheets or files; no other messages, delegation, tasks, routines, trade execution, document issuance, approvals or resumption of previous jobs. Omit secrets and private customer/identity/bank data.

Owner instructions in Delivery-rules.md take precedence. Payment is currently confirmed by a user; a bank API is a future integration. Do not infer physical receipt from allocation or a DO.

## Required answer structure

For every step explain:

1. Trigger and prerequisites.
2. Exact input source and identifying keys.
3. Lookup and matching procedure.
4. Validation and calculation.
5. Exact destination workbook/tab/table and column or range.
6. Literal input versus formula versus intentionally blank field.
7. Write order and resulting business state.
8. Read-back proof before confirming success.
9. User-facing response and stop/escalation conditions.

Label each claim as documented, observed, proposed or unknown, and cite remote source sections. Do not invent SQL schema or imply implementation from a design document.

## Coverage requested

- Current Sheets versus SQL source of truth; workbook/tab/table identities; separate external silver and gold allocation files referred to as "1 1 PD" and "1 1 bars".
- Packing-list ingestion; original source references; bar, supplier, lot, vault, metal, purity, legal company and booking identities; precision/units, counts/totals, OCR uncertainty, missing IDs and available-stock checks.
- Per-client booking-rate FIFO; bar-to-booking-line assignment; partial delivery; number-of-bars constraints; multi-list allocation; exact variation objective, tie-breaks and legal-client grouping.
- Every Silver Delivery A:T column: header, type, source, literal/formula/blank, formula at row r and precision. Safe row selection and protected ranges.
- Every original Silver Booking field changed and the stage at which it changes: allocation, invoice, DO, physical receipt. Flag premature DELIVERED statuses.
- Gold's actual known schema, units/conversions and missing links. Distinguish the 100 g template from a business restriction.
- Variation grouping, weighted booked rates, delivery-day/full-price settlement, taxes/rounding, invoice/CN/DN representation, settlement column T and separate client carry ledger.
- Lock, re-read, backup, exact writes, read-back, release, audit, dedupe, partial failures/retries/recovery, and who may authorize exceptions.
- Corrections, cancellation, reallocation before/after invoice/payment/DO, repeated attachments and cross-supplier bar-number collisions.
- Allotment export tabs/order/formulas, unallocated stock and traceability to bookings/bars/source lists.
- Complete fictional before/after example with two booking rates, three stock bars, two allocated bars, every resulting row value/formula, booking updates, variation and checks. Additional carried-shortfall and multi-list examples.
- Ten tricky scenarios with expected action, plus all unknowns/blockers and exact questions required to resolve them.

The requested response length was 2,500–3,500 words, with complete step coverage prioritized over brevity. The eventual training guide must preserve unresolved limits rather than teach guesses as facts.
