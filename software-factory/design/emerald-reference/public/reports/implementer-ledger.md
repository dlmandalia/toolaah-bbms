# Ledger implementation chunks C03–C05

Owner: ledger implementer. Files: src/Ledger.jsx, src/ledger.css, src/ledger-data.js.

## C03 — Desktop
Implemented compact serif title and three inline summary metrics, customer/purchase switch with search, stacked customer/supplier sections, parent rows with directly nested booking rows. Green outlines and sage booking headings follow the selected image; no separate details column.
Verification: inspected selected source image and binding reference contract. Source-level review checks desktop grid columns and component imports. Browser verification awaits root shell/shared ui integration and independent tester. Not claimed visually accepted.

## C04 — Touch
Implemented phone <600px and tablet 600–1099px anatomy. Shared summary strip, direction tabs and search precede party summaries. Phone booking cards expose calendar/scales/stack icons, date, booked quantity, rate and three actions. Tablet cards expose booking date header, four facts and aligned actions. Collapse/expand stays inline.
Verification: responsive CSS reviewed for constrained widths, wrapping and scoped selectors. Browser screenshot and overflow verification still required.

## C05 — Silver/actions
Metal prop switches labels, booking identifiers and demo rate fixtures. Search filters names/IDs; direction controls touch visibility; parent expansion is independent. Edit opens inline rate form (or calls supplied onEdit). Select delivery opens quantity/date form, validates pending balance, then updates displayed booking actual quantity. Delete removes from demo view only with explicit Undo and preserves underlying fixture history. Status messages are live announced.
Verification: manual source review of state transitions and positive/pending-bound quantity guard. Demo summary fixture values intentionally remain source-like, as contract states. No backend persistence. Build/action tests await integration.

Additional verification: installed esbuild transformSync successfully parsed Ledger.jsx (2026-11-07). Delivery date is retained in the local booking override. Final amount uses booked kg × 100 × Gold rate per10g, avoiding a kg/g conversion error. Independent visual acceptance is pending.

## Integration corrections
Delivery selection now saves preparation quantity/date only. It does not increment confirmed delivered values; progressive preparation detail appears beneath the selected booking. Silver has independent360kg booked/300kg delivered/60kg pending fixtures, CHINTAMANI/NAKODA/SILVER HOUSE parties, rates around₹180,000/kg, and30kg/peti disclosure on preparation. Gold fixture appearance is retained. Ledger background is transparent and outer padding is delegated to the shared workspace. Search width targets the actual .search label. JSX parse passed again after these changes. Earlier description of selection incrementing actual quantity is superseded by this correction.


## First-capture corrections
Phone parent summary visibility now follows aria-expanded rather than DOM sibling position, restoring the three PRITAM stats while collapsed parties stay compact. Removed the extra Add action from the normal reference ledger toolbar; the All workflows route retains booking creation. Changed the ledger root to a named section to avoid nested main landmarks. These are limited source corrections; independent screenshot review remains in progress.


## Final tester corrections
Removed the creation/+ control from the normal ledger. Booking creation remains under All workflows. Rate editing now checks issued or confirmed history: delivered>0 or issued records open an inline read-only field with a persistent warning and an audited-correction link to SCR-19; submission is disabled and save logic also refuses mutation. G-1024, which has no confirmed delivery, remains editable. These guards apply even when the caller provides onEdit. JSX parse verification follows; final browser capture remains root/tester owned.

## C05 final fixture correction — delivery versus rate pending
Supersedes earlier Silver fixture values: sales now total360kg nominal booked,0kg confirmed delivered,360kg delivery pending. CHINTAMANI has150kg across five30kg/peti bookings; S-2106/S-2107 carry null rates and total60kg rate pending. NAKODA60kg, MOONSTAR60kg and SUNITA90kg complete twelve nominal peti. Supplier SILVER HOUSE has120kg nominal purchased/60kg received; METAL SUPPLIERS has30kg pending. Silver rate basis is explicitly exported as /kg; known rates are around₹180,000/kg. Compact Silver-only disclosure distinguishes nominal30kg peti from actual confirmed weight. Gold fixtures and geometry were not changed.

Executed Node strict assertions against the actual imported fixture module: booked360, row quantity sum360, delivered0, delivery pending360, null-rate pending60, rate basis/kg and peti basis30kg all passed. Exported checkSilverFixtureUnits supports repeatable checks. JSX parse passed after fixture changes. Final screenshots remain root/tester owned. Implementation frozen pending explicit review fixes.

## All-route source audit
Authored docs/SCREEN-ACTION-MATRIX.md from actual App routing and all route family components. Covers23 routes, field/action validation, visible outcomes, independent state boundaries, dormant duplicate implementations and demo-only limitations. Includes exact Gold/Silver responsive anatomy and corrected Silver360/0/360kg versus60kg rate-pending distinction. This is a source audit, not an invented full browser pass. No application changes made for this documentation task.
