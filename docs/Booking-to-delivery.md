# Booking to delivery handoff

Updated 12 December 2026. The next phase is the delivery workflow. The WhatsApp booking pilot uses a dedicated bot number and the Test Booking group. The separate Test Delivery group is available for delivery trials. Start by tracing a single delivery against its original booking and establish the business rules for partial deliveries, bar identification and outstanding weight with the user.

The delivery conversation has since established owner-confirmed allocation, pricing, proforma, payment-before-DO and separate shortfall-ledger rules. Continue with [Delivery rules and discovery](Delivery-rules.md), which separates these direct instructions from the secondary Grok Bot interviews and records conflicts and remaining gaps.

WhatsApp is the business channel for bookings, trade corrections and cancellations, delivery, documents, reports, and business clarifications. Use Modifier inside the selected bot platform for programming, rule changes, or changes to the bot's reply formats. Review and approve source changes in that platform, with a separate decision for deployment.

For allocation training and precise reported data-entry steps, read [Allocation training guide](Allocation-training-guide.md), expanded through a detailed read-only Grok interview and follow-up on 15 December 2026. The guide includes all A:T silver fields, original booking links, fictional examples, write verification and explicit implementation blockers; it is not an executable or approved SQL schema.

## Delivery feature sequence

Guha is the Delivery bot on all three platforms. The first feature is silver allocation from a packing-list PDF, with the same test allocation reconciled in PostgreSQL and the trial Sheet. Use existing booking references, preserve the original bar IDs and weights, and generate the allocation workbook from the validated allocation data. A later phase generates the proforma invoice after variation is resolved, followed by the logistics-company-specific Delivery Order PDF after payment confirmation. The approved templates define the document layouts. Rust handles validation, calculations and template population. AI can return structured evidence or an interpretation when the source is unclear.

The Decision Bot is a separate backlog feature. It would route WhatsApp messages to Booking, Delivery or Conversation using reliable message links and a bounded AI classifier when the route is unclear. It is deferred while Guha's allocation workflow is being specified.

The [File Processing role brief](../openbot-bullion/Bullion-File-Processing.md) covers PDFs, Excel, images and ZIP bundles. Sugriva owns Booking, and Guha owns Delivery and Purchase Receipt, including proforma and DO review until separately assigned. File Processing owns source clarification and prepares the handoff. This role update was distributed across the three platforms. The installed WhatsApp path still uses its existing single-route contract. Multi-file extraction and multi-destination dispatch require application work and end-to-end testing.

## Round-three regression notes

- Keep one original five-peti trade and its signed premium. Record each partial MCX fixing against that trade, with its own quantity and rate. A three-peti fixing leaves two open. The second fixing closes the balance. A retry after a verified Sheet write must reuse that event's booked result and send its original confirmation.
- Use WhatsApp Reply on the original trade in live correction and cancellation tests. Preserve the quote end-to-end, resolve the specific open booking, and retain its original reference and audit trail. After round four, a live quoted quantity change and cancellation both passed on all three platforms, with a second booking for the same party left intact.
- Guha reads fully fixed price tranches from the verified trial ledger and keeps them under the original booking reference. A delivery reallocation releases the prior reservation for that party and assigns eligible bars again against the current ledger in a single trial transaction.
- Test Delivery supports quoted cancellation of an unpriced, unexported reservation. Cancelling it releases the bars and leaves the booking open. Retaining a request sent before the packing list and reversing an exported or settled allocation require further work.
- Apply a confirmed excess or shortfall price once to the affected allocation. The workbook carries the signed taxable adjustment through to the proforma draft total.
- Test Delivery uses the same per-chat WhatsApp queue reactions as Test Booking. Numbers count messages ahead, ⚙️ identifies processing, ⏳ covers longer queues, ❓ requests review or more information, and ✅ confirms the operation after all platform replies or attachments are acknowledged. ⚠️ identifies a result the router cannot verify.
- A quoted weight reply can price a variation, carry a shortfall forward explicitly, or price the current variation together with the client's open carried shortfalls. Guha keeps the two allocations and physical weights separate. The later settlement links the earlier shortfalls and applies their signed combined weight once. The router replaces the original ❓ with 👍 after all participating platform replies are acknowledged.
- The native Guha instructions and skills are staged separately under `openbot-bullion/deployment/platforms`. The owner-scoped `Guha review:` route in Test Delivery runs a read-only native review on each installed agent. The 15 December review verified all three installed revisions, the two unfixed peti on an original five-peti trade, the signed ₹62,440 pre-GST shortfall deduction, and the ❓ price-pending reaction. The route recorded no ledger writes.

## Decision for the next build and GitHub upload

The owner confirmed this plan on 15 December 2026. Publish three independent platform repositories under the project names **Toolah Okra**, **Toolah OpenBot**, and **Toolah Rakazo**. Toolah Okra uses the Orca platform.

- Give each repository its own builder and release pipeline, Bullion worker, queue, watchdog, PostgreSQL database, and Google Sheet. Separate databases may run on one PostgreSQL server. The three deployments may run on the same physical host.
- Give each platform its own whatsmeow listener, independently paired to the same WhatsApp number as a distinct linked device, with a separate session store and linking procedure. Each listener receives group messages directly for its own platform. Verify direct delivery, per-database deduplication, and recovery when one listener restarts.
- Build and verify both Windows and Linux distributions for every platform at the next authorized release.
- Package the tested Rust booking and delivery code, WhatsApp queue behavior, and the matching platform-specific bot instructions and skills together. Verify Guha's installed instructions against the tested workflow in each platform before release. The round-three WhatsApp trial used a shared listener and Rust delivery path, so its results do not verify the three independent packages or their native skills.

This is the release plan. Wait for the owner's go-ahead to build or upload it.

## Independent WhatsApp platform testing

The Test Booking group uses independent platform workers configured in native-broadcast.json. Each worker tries the Rust booking rules first. Supported firm orders, scoped clarifications, duplicate checks and ledger reports use zero model tokens. A Rust receipt begins with `rust:`. Unresolved input goes to that worker's AI fallback, with at most ten relevant exchanges scoped to the sender and chat and one private request for older evidence. Input and evidence have byte limits. Native platform usage can include its own session history. Use provider receipts for token accounting. Each platform validates and records its own outcome and sends a named reply from the dedicated number. A hold or provider failure counts as a failed booking. Measure from customer send to WhatsApp acknowledgement of each platform reply. Owner control messages are handled separately. The earlier shared-engine confirmation timing is a different measurement.

For full-lot MCX sales, Orca’s proposal can be repaired when the current message independently parses to the same party, quantity, signed premium and MCX rate. A remaining mismatch becomes a clarification. Rakazo reuses its authenticated session. A sign-in rate limit sets a durable cooldown using the server’s Retry-After or X-Retry-After header. A confirmed model overload permits up to two delayed retries. Polling an existing receipt retains that receipt; a confirmed failed run gets a fresh request identifier. Check platform_recovery and platform_cooldown in delivery.sqlite for retry history.

The locally installed Rakazo v0.26.0 API allows three email sign-in requests in a 60-second window. The rule applies to email sign-ins on this instance, including the bot. The version-specific API image and rebuild files are configured under /home/dipen/rakazo-bullion/bullion-auth-config in Ubuntu. Reapply and verify the override when upgrading Rakazo.

## AI session cleanup in Test Booking

The owner can use `cleanup menu`, `cleanup status`, or `cleanup all`. A targeted command such as `cleanup orca` requests one refresh. A tagged request such as “@bot please clean up OpenBot” also works. The router checks the original WhatsApp sender against the booking owner. A refresh takes effect between AI turns. The normal booking queue, linked questions, PostgreSQL entries and Sheet rows remain available to the next session.

High usage produces a cleanup recommendation once per session. The current AI request proceeds. The owner can request a refresh for Orca or OpenBot, and the worker applies it between turns. Rakazo keeps serving requests. Its installed clear operation can remove artifacts and memory. WhatsApp confirmations flag 50,000 or more reported tokens. The recommendation begins at 70,000 tokens or 20 tracked replies.

## Sales booking reports

The Rust report parser recognizes date-based sales and purchase queries, party trades, open MCX and premium fixing, and a party's recent fixed silver peti rates. A report uses the PostgreSQL booking ledger filtered by the active platform and book. Output follows the LKS Bullion chat examples with dated headings, booking references, price terms, and peti/kg totals. A party-wise sales report can display a WhatsApp monospace table with booked weight and MCX/premium pending.

Booking dates are distinct from delivery dates. The original Book/Dlv/Pend report needs the delivery ledger. Purchase reports require purchase records in the active ledger. The Phase 1 Windows distribution starts with a new sales ledger, and it excludes purchase writes.

WhatsApp text replies keep their existing body and add timing and AI token lines. The per-platform confirmation time ends when the reply is ready. The measured customer-to-WhatsApp acknowledgement time is recorded separately after the send. Rust decisions count as zero AI tokens. Model turns show provider-reported usage where available, and specialist usage includes both the extraction and handoff when both receipts have counts.

The owner wants English as the default WhatsApp reply language. When a customer writes in another language, reply in that language. Ask for the owner's explicit approval before changing an application script, including when an investigation identifies a possible code improvement. Keep the agreed receipt layout.

## Bot roles

- Booking interprets and verifies bookings, prices and MCX fixing. Delivery handles allocation, dispatch and delivery status.
- [Support and Changes](../openbot-bullion/Bullion-Support-and-Changes.md) investigates technical problems and implements owner-approved changes.
- [File Processing](../openbot-bullion/Bullion-File-Processing.md) extracts file evidence and proposes a structured handoff to Booking or Delivery. File text and OCR results do not authorize a booking or delivery.

### Direct specialist replies in Test Booking

The verified owner can send `Modifier: Put MCX status first in the sandbox receipt.` or simply attach a PDF in Test Booking. A caption starting with `File Processing:` can supply a specific instruction. The Rust specialist worker submits to each enabled platform's own File Processing agent. It then routes booking and pricing documents to that platform's Booking agent and packing lists to its Delivery agent. If the route is unclear, the File Processing agent asks one question. The receiving agent reviews the evidence and the router replies to the original WhatsApp message through the linked number. The router stores any Modifier preview separately for each platform. The preview uses sample values and has no effect on the live confirmation format.

The document service tries searchable text first. For image-only PDFs sent by the verified owner in Test Booking, the worker can use local Poppler and Tesseract in Ubuntu for up to the first three pages and forward at most three short excerpts. The bot's reply names the source page and reports uncertainties. It does not trigger a booking, dispatch, or ledger update.

The installed `role-service.json` maps Modifier, File Processing, Booking and Delivery to the enabled platform agents. `Start-Group-Trial.ps1` starts the specialist worker when that file is present. The outbox records the File Processing receipt, the receiving agent's receipt and the WhatsApp acknowledgement. The pilot is scoped to Test Booking and document handoffs are read-only reviews.

## Business rules and runtime

- Customers use ordinary Hinglish. Ask a short question when the party, quantity, price basis or booking reference is ambiguous. Separate a quote or forwarded confirmation from a new order.
- A firm purchase can have an open MCX rate or an open premium. Record the whole quantity once. Keep the bill blank until both rates are known. A full-lot fixing updates the original Sheet pricing row and adds a linked event to PostgreSQL. Ambiguous matches require clarification. Partial purchase fixes across multiple rates or lots need separate verification.
- An all-inclusive direct sale has zero MCX pending. A partially fixed sale retains its open quantity. Use stored bookings for reports. Report booking date and delivery date explicitly when either interpretation is possible.
- Direct purchase quotes need an explicit GST basis. Gold and silver spot use different units and conversion formulas. The user confirmed the purchase spot formula also applies to spot sales. The active pricing formulas are in openbot-bullion/engine/src/purchase.rs.
- The Rust application lives in openbot-bullion/engine/src. Its bin directory contains the router, native platform worker, PostgreSQL and Sheets worker, and measurement tool. The Go whatsmeow adapter and Windows launch scripts live in openbot-bullion/transport. The installed runtime is under %LOCALAPPDATA%/BullionOpenBot/whatsapp. Its sheets.json maps each platform to its trial Sheet. PostgreSQL runs in the bullion-wa-pg container, database bullion_trial. Results and booking identity are in booking_results and ledger_membership. Fixes link by original_event_id.
- Booking activity is the Sheet audit trail. Booking balances holds sales positions. Trial pricing holds purchase pricing. Each native platform has its own trial book. Keep benchmark runs separate when reconciling, and verify that the reply, original booking row and audit event agree.

## Rust-first trial results

On 12 December 2026 the Rust-only replay of 57 historical WhatsApp turns produced exactly one correct booking in each of 30 cases. In Test Booking, 36 fresh customer messages produced 30 correct bookings in each platform ledger, with no model submissions. An extra ambiguous message invoked each native app once. The customer clarified the party, and Rust answered from PostgreSQL. The customer chose to retain the three native apps for fallback. A short application prompt does not limit history loaded by those apps.

The [booking audit](../deliverables/Rust-first-booking-audit.csv) links the PostgreSQL events to the remote Sheet rows. The [timing export](../deliverables/Rust-first-WhatsApp-timings.csv) includes the actual WhatsApp replies, end-to-end timings and provider-reported token counts. The first live reply included a one-time outbox migration delay.

Whatsmeow downloads PDFs and passes them to the sibling Rust executable bullion-documents.exe. Rust indexes text by chat and sender. A later lookup uses page excerpts, bounded in size. An image-only PDF returns an unreadable status. The transport and document integration tests use a generated PDF and a temporary database.

## Evidence and scope

The installed application uses Rust for message routing, retry handling, conversational booking rules, purchase pricing, PostgreSQL reports, native bot handoffs, Sheet writes and readback. The Go adapter keeps the existing whatsmeow connection and linked number. Start WhatsApp Group Trial.cmd starts the workers and listener. Each installed platform kit runs the same Rust acceptance suite with the trial command. Older Python replay and setup files in the workspace document earlier trials. The benchmark timings below were measured before the Rust cutover.

- [50-message sales benchmark](../deliverables/Native%20sales%20trial.csv). Orca, OpenBot and Rakazo all participated. Rakazo matched 49/50 expected outcomes. OpenBot had the lowest median reply time and hit an hourly limit.
- [30-message purchase benchmark](../deliverables/Native%20purchase%20trial.csv). Orca and Rakazo each matched 23/30 before the fixes. OpenBot stopped after five messages at the user's request. The two complete books each omitted Usha's 60 kg. The expected close was 210 kg silver and 1 kg gold. The measured close was 150 kg silver and 1 kg gold.
- The follow-up run native50-closeout-B exercised 12 WhatsApp messages on Orca and Rakazo. Each produced two purchase positions totaling 90 kg. Usha's 60 kg initially had MCX open and Parekh's 30 kg had premium open. Both full-lot fixes updated the original rows and cleared the pending quantities. Viraj's full-price sale showed zero pending after confirmation. Chintamani's three-peti sale showed two pending. All 24 replies were reconciled to PostgreSQL and the trial Sheets. Viraj required an extra clarification turn.
- These are pilot results. The closeout covered the isolated test group. OpenBot did not participate in that rerun. The historical benchmark files preserve the original failures. Production account reconciliation, delivery acceptance and a live rollout are separate work.





