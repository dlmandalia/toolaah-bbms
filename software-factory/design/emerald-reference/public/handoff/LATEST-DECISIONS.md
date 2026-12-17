# Latest decision reconciliation — 7 November 2026

This file and the current screen contracts take precedence over earlier copied G09/G10 language. Other feature-specific gates remain limited to their stated unresolved evidence.

Source: confirmed handoff Q&A Q2–Q7 appended in software-factory/00-SOURCE-AND-DECISIONS.md. These were newer than the numbered 1.3 screen/gate package when this design was prepared.

- Cancel only the outstanding booking quantity. Preserve original commercial booking, issued/cancelled documents and confirmed receipt history.
- Unissued selection may be changed or removed without retaining selection-change history. Automatically unwind pending dependencies in reverse order before releasing selections/bars.
- If an external tax invoice exists, keep cancellation pending and bars reserved until operator confirms the accountant cancelled it.
- Buyback is a separate purchase at its agreed price, not a negative sale. No automatic financial adjustment.
- Explicitly link the undelivered sale and buyback. Offset matched outstanding quantity; retain both trades and prices, label Closed by offset; no physical stock, delivery or automatic money movement.

Additional latest project decisions recalled from supermemory:

- ◪ Phase-one payment status is advisory. Missing payment or outstanding balance above ₹1 lakh does not system-block continuation. Optional note can record dealer context; no mandatory approval checkbox.
- ◪ Offsets require the same legal company and metal; partial offsets are allowed.
- ◪ Offset entries can be edited directly, updating linked offset quantities and outstanding balances while retaining both original prices. Production must retain edit provenance and use version/concurrency validation.

The website demonstrates these interactions locally. API/schema additions for cancellation/offset and authoritative storage remain production implementation work. Older supplied OpenAPI remains traceability material, not proof that these additions already exist. Generic hard-delete/restore policy must never be inferred from session-only Delete demo/Undo.


## Latest Contacts requirement — 7 November2026

Nickname → expandable legal companies → per-company details. Every legal company requires its own WhatsApp/trade-confirmation phone value. The same number may be shared by multiple legal companies; it is not unique and is never a company identity key. Normalize whitespace/parentheses/periods/hyphens away and store plus-country-code international format with7–15 digits and nonzero first digit. Saving requires a valid value; directory search includes stored phone and every company displays its number. Purpose: trade confirmations and operational WhatsApp contact. Any future message context must identify the legal company and relevant trade reference; sharing a number must never merge company identities or message histories. No phone ownership or WhatsApp verification is claimed. This preview stores locally for the session; tel links only, no WhatsApp sending is enabled.
