# Installed Bullion pilot

The installed application uses Rust for message routing, retry handling, conversational booking rules, purchase pricing, PostgreSQL reports, native bot handoffs, Sheet writes and readback. The Go adapter keeps the existing whatsmeow connection and linked number. Start WhatsApp Group Trial.cmd starts the workers and listener. Each installed platform kit runs the same Rust acceptance suite with the trial command. Older Python replay and setup files in the workspace document earlier trials. The benchmark timings below were measured before the Rust cutover.

[Booking and delivery handoff](../docs/Booking-to-delivery.md)

## Earlier offline demonstration

**Try Bullion.cmd** opens a local test desk. Enter `2 peti -1100 demo metals`. Choose **y** when asked to replay it. You should see one demo booking followed by a duplicate result. Try `2 peti -1100 unknown`, `MCX 169151`, or `packing list` to see review routing. All rates, limits and party names accepted by the demo are test data. No customer messages or Google Sheets writes are enabled.

The booking executable records the input, outcome and source ID in a local SQLite ledger under LocalAppData/BullionOpenBot/demo. Before a new accepted booking it saves the prior committed database alongside it and checks the stored result. A retry with the same ID returns the earlier result. Conflicting content with the same ID requires review. Run **Review-Demo.ps1** from PowerShell to try a synthetic exception with your existing Codex sign-in. That example is a separate manual AI preview, never a production instruction.

## OpenBot morning test

OpenBot is signed in with your existing ChatGPT subscription. The local server contains Hanuman, Sumantra, Sugriva, Guha, Shabari and Nala in the **Bullion Business** channel. The import package is available for a fresh installation. OpenBot assigned numbered names to copies of the shared bullion-review skill during import.

Open **Sugriva** to see the booking smoke test. Open **Nala** to discuss a proposed rule change with examples, affected roles and tests. Dipen approves business-rule changes before activation.

Use one of the following WhatsApp options for the dedicated test number when you are ready to pair it.

## WhatsApp choices

**Direct test adapter** for the bullion group workflow: Run `bin\bullion-whatsapp.exe -fixture` to exercise the Go-to-Rust connection offline. Run it again to see duplicate handling. For pairing, run `bin\bullion-whatsapp.exe -pair` and scan the QR on the dedicated test phone. Pairing alone processes no messages. Restart with `-pair -test-chat "EXACT_TEST_CHAT_JID" -test-sender "EXACT_TEST_SENDER_JID"` only after confirming the IDs. The adapter allows one exact chat and sender; use a fresh shadow ledger per identity when changing tests. Group text does not need a mention. Messages and decisions remain local. The prototype has no outbound sender, Sheets writer, automatic AI dispatch, or support for media, historical synchronization or correction processing. Stop with Ctrl+C. Pairing state is outside OneDrive in LocalAppData/BullionOpenBot/shadow.

**Built-in OpenBot bot number**: Marketplace → Apps → WhatsApp → Legacy: link a number as a device → A number only for OpenBot. Pair the dedicated number, pick the agent and explicitly allow the test group. This is an independent connector using Baileys; group conversations start on mention or reply. It does not call our Rust engine automatically. OpenBot's official Agent Platform option is for conversations with the owner. No phone number is provisioned by these tools. Both linked-device approaches use unofficial clients and may be restricted by WhatsApp.

## Evidence and limits

The deterministic demo recognizes silver premium sales, premium sales with an in-range MCX price, and direct GST-inclusive sales dated Saturday in India. Try `demo metals 2 peti Friday delivery -200` or `1 peti -200 demo metals 164479`. The two accepted customer aliases are synthetic. The archive supplied an empty exchange-holiday list, so other dates require review for direct GST pricing. An unrecognized input can create a review record but cannot confirm an order. The prototype has no customer account mapping, production deployment, unattended recovery or live latency measurement. The receipt, booking, acknowledgement and physical delivery decisions remain separate. Production migration requires confirmed rules, source-of-truth choice, callback authentication, stable customer identity, retention and access controls, and independent reconciliation of restores and retries.

From this directory, run `cargo test --manifest-path engine/Cargo.toml --test verify_database` to verify the Rust executable. The test uses synthetic bookings in a temporary SQLite ledger and checks concurrent retries, reviews, snapshots and backup restoration. Historical replay results are in history-results.json.

Sources: [OpenBot release](https://github.com/nightly-labs/openbot/releases/tag/v0.88.0), [OpenBot WhatsApp documentation](https://github.com/nightly-labs/openbot/blob/v0.88.0/docs/messaging.md), [whatsmeow](https://github.com/tulir/whatsmeow).


To identify the two WhatsApp test IDs locally, use the adapter's -pair -identify-test options and send the exact text BULLION TEST IDENTIFY from the test sender in the test chat. Only that marker prints IDs. See Evidence.md for the December 4–11 migration cases and the rules they exercised.
Verified inside OpenBot on December 12: Sugriva ran imported/Test-Sugriva.ps1. The Rust process accepted one sale, suppressed its replay and recorded an unknown party for review. An independent SQLite read confirmed exactly those two stored events. Ask Sugriva to run that file again for a fresh demonstration.

