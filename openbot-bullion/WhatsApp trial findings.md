# WhatsApp booking and delivery trial

The scored sample is the first 50 sequential inputs (34 booking, 16 delivery). Before the revised cap arrived, 65 inputs had completed. Cases 51–65 remain in the trial sheets for audit and are excluded here. The earlier burst is a separate run. Each new input waited for three named WhatsApp receipts, backed by a PostgreSQL read and a readback from the corresponding Sheet. All 150 scored rows were independently found in the three Sheets after the run.

## What happened live

Each engine recorded 12 intended bookings, returned the expected review on 17 inputs, referred 19 business actions or inquiries to review, and incorrectly booked two sale-shaped messages from the delivery group. The three platforms agreed because they ran the same Rust rules. The 29/50 score measures expected actions, including appropriate referrals. It does not establish that customer questions were answered.

| Platform | Rust execution median | Routing to PostgreSQL median / p95 | Routing to WhatsApp send acknowledgement median / p95 |
|---|---:|---:|---:|
| Orca | 25 ms | 0.405 / 0.940 s | 9.324 / 38.795 s |
| OpenBot | 25 ms | 0.410 / 0.924 s | 9.432 / 39.073 s |
| Rakazo | 483 ms | 1.148 / 1.746 s | 10.093 / 17.132 s |

WhatsApp timing ends when the bot’s send call returned. The signed-in client also displayed the replies. Its per-message visibility timings were not retained for the full sample. The first case includes recovery from a Sheet readback comparison error. A Rakazo container restart affected the second case, where a retry reset its routing clock. The Sheet receipts include connector scheduling, write acknowledgement and readback. Native AI time is outside these measurements. The five-millisecond gap between OpenBot and Orca on median PostgreSQL time does not support selecting a winner.

## Failures and changes after the run

* Customer follow-ups lost their link to the original sale. In the live run Nakoda booked two peti at a premium of −2,475. The next messages fixed one peti at 154,820 and specified 154,850 for the second. All engines asked for a reference. The revised Rust engine resolves an explicit customer and order size in the same conversation and sender’s ledger, records the original event ID and individual rates, and checks remaining quantity. An ambiguous or inconsistent match stays in review.
* Delivery messages entered the booking parser because the receiver assigned the booking chat type to every group. The registered trial delivery group now routes to delivery review. The two false bookings disappeared in replay. Actual dispatch or final settlement still needs evidence.
* The full-price wording “1 peti full price … per kg all inclusive” was unrecognized. The parser now supports that wording under the existing Saturday GST-inclusive rule.
* Unresolved messages now ask the native agents for a proposed action with supporting ledger events or a customer clarification. PostgreSQL export runs before the native call. On the ambiguous 154,900 test, OpenBot correctly asked which customer and booking. Orca requested clarification but narrowed the choices to Nakoda despite a second open customer. Rakazo recorded a completed run; the answer text was not verified. AI proposals have no authority to change the ledger. Automatic delivery of an AI-authored clarification to WhatsApp remains unverified.

## Replay on the upgraded installed engines

All three produced identical results across the 50 inputs. Each matched 38 expected actions, up from 29. Nakoda’s two original peti closed at [154820, 154850] with zero pending and an explicit link to the first message. No extra WhatsApp messages were sent for the replay. Twelve actions still needed help: three MCX-first messages, three later completions, four customer fixings, and two balance inquiries. The parser still needs a first-class open MCX position and allocation by original booking line for these workflows. The trial traffic is a templated synthetic sample and the score is an in-sample replay, not a forecast of live accuracy.
