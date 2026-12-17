# Ledger build

Owned files: src/Ledger.jsx, src/ledger.css. Read the binding reference contract, inspected the accepted sage image, and ran the requested UI/UX Pro Max focused search (compact table/touch targets). Kept inline booking cards on tablet and phone; no detail split.

Interface: Ledger({metal='Gold', onNavigate, notify, onEdit}). onNavigate uses SCR-07 for Add booking (actual shared booking form). onEdit optional callback receives the current record; absent callback, Edit opens inline rate form. Root owns metal tabs (SCR-05/SCR-06). Mounted component retains direction, expansion, edits, preparations, removals and undo across metal/navigation changes.

Interactions: customer/purchase segments and search; company expand/collapse; inline edit; sales Select delivery / purchase Record receipt preparation with quantity validation; preparation does not increment delivered/received; session Delete / Undo. Removed records reduce visible party counts/quantities and sales summary quantities. Remaining total is explicitly 'Review total' after deletion to avoid inventing an unapproved monetary formula. Default source fixtures and initial 20.500/2.000/18.500 summary retained. Child final values follow the accepted image's rate fixtures rather than introducing a new qty x rate formula.

Known integration: TradeForms has separate rows; its saves require root/shared-state integration to appear in this source ledger. Source fixture party totals remain illustrative when rates are edited. Session data has no durable backend/history claim.

Validation: npm run build succeeded (Vite production compilation plus Sites bundle preparation). No browser operation or visual-QA pass claimed; root owns browser verification.

## Saved-booking integration completed
Ledger listens for `window` event `bbdm:booking-saved`; detail is the raw TradeForms record `{id,party,metal,kind,qty,confirmed,rate,premium,date,selected}`. It appends or replaces a matching record within the company/direction, expands that company, preserves saves across metal changes, and adjusts quantity summaries by explicit deltas. Added parties retain illustrative total label 'Review total'; null rates display 'Pending'. No monetary formula was added.

Compact Plus button beside search emits `bbdm:booking-context` with `{metal,kind:'SALE'|'PURCHASE'}` before calling onNavigate('SCR-07'). Touch metal switching remains root-owned. Feedback close uses real Icon.

Validation: production build passed after integration; three Node tests pass for append, source replacement, metal filtering, new supplier and pending-rate display (`node --test tests/ledger.test.mjs`). No visual browser QA claimed.

## Phone action disclosure precision
Inspected evidence/phone-source.png. Phone cards now disclose actions only for the focused booking (defaults Gold G-1024 / Silver S-2001). The bold booking-ID button has accessible 'Actions for {id}' label and aria-expanded and toggles focus without inserting a new row. Tablet and desktop action rows remain unchanged. Single-booking company rows show their actual rate rather than Multiple rates. JSX syntax parsed after changes; browser geometry remains root verification.
