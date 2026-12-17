# Implementation sequence for the software factory

Version1.4 · Final Q1–Q60 reconciled. Complete agreed phase one must pass before handover; slices organize implementation, not a reduced release. No production build is claimed or requested by this specification work.

## Kickoff and execution boundaries

Before parallel implementation, owner verifies supported Windows Server2019-compatible runtime/framework/dependency versions without assuming Linux, records layout/migration owner/build-test commands, and freezes exact repository-relative Create/Modify/Delete paths plus named fixtures for the first slice. Before later slices start, attach their exact allowlists, API/schema changes and tests. Until then a slice is planning-level, not zero-decision executable instructions. This engineering kickoff is not a new business approval gate. Shared schema/API/numbering owner coordinates all specialists; UI and API use identical services.

## Ordered slices

### T01 — Deployment foundation and account access

Dependencies:none. Establish chosen compatible stack, PostgreSQL migrations, IIS HTTPS reverse proxy/Windows services and protected local data paths. Implement ADMIN plus multiple equal-access DEALER accounts, login/logout/CSRF/session revocation, hashed credentials, ADMIN dealer create/reset, in-app password change and ACL-protected local admin reset utility. No email reset/public registration.

Acceptance: dealer and API key cannot administer users/settings/keys; ADMIN reset revokes target sessions; hashes/credentials absent from logs; clean build/setup with synthetic data. Actual domain is later configuration; certificate provisioning/renewal verified at deployment.

### T02 — Own issuers, nickname hierarchy and API keys

Dependencies:T01. Own companies/details/logo, nickname→legal companies→contacts, required company international tradeConfirmationPhone (+7–15digits), shared number permitted. ADMIN key issuance with all business access/default, expiry or no-expiry and immediate revoke; settings ADMIN only.

Acceptance: issuer scoped record creation and reads, phone format/shared-number cases, no silent company choice, no sending integration, show-once key secret; all dealer accounts have same business access.

### T03 — Complete trade calculation and profiles

Dependencies:T01/T02. Reference plus signed premium, Outright and Spot for both SALE/PURCHASE and GOLD/SILVER. USD/troy ounce spot+premium, manual reusable editable FX and per-unit duty, exact workbook constants; source GST/TDS versioning. Full Decimal precision and nearest final INR ties toward zero, explicit roundOff; adjustment tax external.

Acceptance: all06 fixtures and positive/negative half ties; no premature line rounding; original issue snapshot stable after profile change. Implementation verifies compatible decimal/render dependencies at kickoff rather than inventing versions here.

### T04 — Bookings, planned units and backdated opening bookings

Dependencies:T02/T03. Separate commercial/nominal/physical entities, immutable original snapshots, effective dates and server actor/enteredAt, ledgers and fixing lineage. Opening is manual; no historical spreadsheet import.

Acceptance: 1kg gold→ten100g units; four petis→four30kg units without bar IDs; partial fixing10→4fixed+6pending conserves root; original10 with3+3 receipts leaves4 before offsets/cancellation. Concurrency/version retry tests.

### T05 — Supplier requested portions, reviewed intake and opening stock

Dependencies:T04. Purchase portion before supplier DO/packing list, structured review/mixed metals, duplicate suspicion supplier+brand+bar ID with dealer reuse/distinct resolution. Private files and actual scan/hash. Manual backdated opening_stock origin alongside intake origin.

Acceptance: purchase100/request50/files alone does not receive; supplier receipt/collection availability distinct; repeat file/row no duplicate, shared serial different supplier/refinery not merged; one physical bar never double allocated; opening enteredAt/effective date separate.

### T06 — Dated delivery selections and concurrent reservation

Dependencies:T04/T05. Explicit whole-bar pairing, optional labelled booking/stock FIFO previews, nominal entitlement locks and bar/selection uniqueness. Unissued selections editable/deletable without user-facing change history.

Acceptance: different bars cannot overconsume same booking; same bar one winner; mixed issuer/company/logistics rejected; selecting never means received; explicit choices remain authoritative.

### T07 — Manual money and advisory allowance

Dependencies:T02/T04. Independent payments/company balance observations, signed customer nickname aggregate, default100000 editable allowance, missing0 aggregate with company warning; no supplier allowance.

Acceptance: payment does not change balance; credits net debts under nickname; multiple booking links count payment once; missing/over-allowance payment or signed bill pending never blocks processing or asks approval. Historical asOf/knowledge cutoff correct.

### T08 — Silver openings, shortage and automatic excess credit

Dependencies:T02/T03/T04. Company/relationship/issuer account, manual dated opening, PRICE_ALL/CARRY_ALL shortage (no mixed), automatic excess absorption from eligible same-account credit then mandatory price remainder, pending-rate warnings and current-PF/later-settlement placement. Full/partial later carry pricing/source allocations remains included.

Acceptance: customer credit1 plus30/30.5 leavescredit0.5/no money;30/31.5 consumes1/prices0.5; mirrored supplier examples; source/net caps and simultaneous absorption/pricing prevent double use; NOT_CHOSEN or rate pending warns; no adjustment tax/automatic manual balance changes.

### T09 — Explicit supplier/customer receipts and later reconciliation

Dependencies:T05/T06/T08. Stable evidence identity independent of route/key/dealer, nominal-only receipt optional typed selected scope, physical whole scopes, partial receipt, late bar/weight linking without recount. No payment/bill/DO prerequisite for evidenced nominal receipt.

Acceptance:10→3→3→4; purchase100/request50/receipt50 leaves50; cross-key replay one effect, conflict409; partial posting only received scope; already reconciled bar cannot separately receive; account/stock/nominal/audit atomic rollback and retry.

### T10 — Issuer FY DO/PF snapshots and worker

Dependencies:T03/T06/T07/T08. Independent issuer/kind/FY counters, immutable snapshot/locks before render, private PDF/checksum/job recovery; DO then PF exact scope. Pending payment/bill/rate components advisory and unresolved amounts explicit.

Acceptance: DO/PF2026-27 counters independent per issuer; duplicate displayed text different issuers permitted; cancelled number never reused; issuer logo/settings changes new issues only; PDF1/50/200line pagination, complete physical/fixed price guard, crash after file write, render/cancel race, no payment approval step.

### T11 — External bill and reverse-order outstanding cancellation

Dependencies:T09/T10. Bill can attach later, warning only. Outstanding booking/delivery unwind retains original/issued/confirmed history. When invoice exists wait for recorded accountant cancellation, then PF→DO→reservation→selection. Cancelled outstanding quantity only; no financial adjustment.

Acceptance: pending invoice cancellation holds bars; confirmed goods protected; no automatic available return; unissued delete no user-facing history. Exceptional issued/confirmed edits remain deferred SOP, not newly designed forced reversals.

### T12 — Buyback and editable commercial offsets

Dependencies:T04/T06/T11. Buyback PURCHASE separate price; explicit same issuer/company/metal full/partial offset and ordinary edit recalculating both sides. Label Closed by offset; unmatched stays open.

Acceptance:30sale/10buyback offset10 leaves20sale; edit5 leaves25sale/5purchase; no receipt/stock/weight/money effects; lock both bookings, cap remaining capacity and protected scope. No negative sale.

### T13 — API parity, dashboards and mobile completion

Dependencies:T01–T12. All-business key supports complete ordinary sale/supplier/offset/settlement/opening paths, key cannot security-admin. Queries/history/status/private files, structured errors, exact versions/ETag, seven approved navigation areas and supporting forms reconciled to Q60.

Acceptance: complete API-only and UI scenarios; revocation/retry; matching business state across dealers; nominal/actual/offset/pending figures distinct; mobile320/390/768 and desktop1440 plus keyboard/loading/error/conflict. Design/tree structure retained while obsolete form behavior removed.

### T14 — Windows operational acceptance and complete handover

Dependencies:T01–T13. Configure actual domain/HTTPS/certificate renewal, ACLs/services/firewall/secrets, automated database+private-file backups same VPS,7days cleanup/status, restore manifests/job/evidence checks. Manual opening entry walkthrough, no historical migration.

Acceptance: all09 scenarios pass with concrete evidence; restore demonstrates RPO15m/RTO4h for recoverable same-server failure only and states total-VPS-loss limitation; last backup success visible, seven-day cleanup, costs disclosed. Complete agreed phase one delivered; no synthetic demo substitutes for real working acceptance.

## Stable checkpoints and done

AfterT01–T04 demo admin/dealers→issuer/company→calculation→booking/fixing. AfterT05–T09 demo incoming request/receipt→selection→silver/manual money→nominal/physical reconciliation. AfterT10–T13 demo documents→pending bill→ordered cancellation→offset→API/mobile parity. T14 is complete handover. Each slice needs stable build, real persistence/shared services, meaningful negative/concurrency tests and updated contracts/migrations. Do not introduce unapproved live market/Tally/bank/message integrations or historical migration.
