# Bullion WhatsApp historical replay

12 December 2026. Sources are the two WhatsApp ZIPs received by the dedicated number. The originals are stored under the current user's local BullionOpenBot/training directory. The comparison ran the Rust classifier offline and made no booking writes or WhatsApp sends.

## What the script would have recognized

The installed Rust classifier accepts synthetic party names. Its raw-input result on the two exports was zero automatic sales. The candidate first matches one unambiguous party from the existing 15-entry dictionary. It normalizes an explicit silver unit label or a separated premium sign, delegates the complete sale to the existing parser, and restores the canonical party. It only attempts sales in the Bullion export. A delivery discussion can quote a fully formed sale without authorizing another one.

| Group | Timestamped entries | Authored messages | Current automatic sales | Candidate automatic sales | Candidate on later quarter |
|---|---:|---:|---:|---:|---:|
| LKS Bullion | 947 | 941 | 0 | 49 | 3 / 236 |
| LKS Delivery | 172 | 166 | 0 | 0 | 0 / 42 |
| Combined | 1,119 | 1,107 | 0 | 49 | 3 / 278 |

The all-message rate is 4.4% overall, 5.2% within Bullion. The later quarter counts chat messages in export order, including answers, questions, corrections and attachments. It is a historical check. The pre-existing dictionary, Rust engine and older fixture set may reflect overlapping history. WhatsApp text exports also omit some reply relationships. The replay used available earlier reply/edit flags on exact group, minute and text matches.

## Field checks and limitations

In the later Bullion slice, the chat references 18 silver booking serials from 140 through 157. The three candidate matches correspond to 143, 144 and 153. Each agrees on party, peti count and signed premium with its subsequent chat confirmation. This is 3 of 18 in that serial range. A booking can span several messages or share one message with another booking. A chat confirmation establishes what was reported. A ledger audit would be needed to establish what actually posted.

On the older labeled fixtures the candidate returned the expected canonical party, quantity and applicable price and delivery fields on 11 of 11 positive sales. It made no sale on 36 negative cases or five positive purchase cases. Those purchases still need their own handler. The 49 historical matches count recognized messages and can include repeated instructions. They are not a verified count of unique transactions.

## What the media showed

The Bullion archive contained 26 PDFs, six JPEGs, three contact cards and three workbooks. Delivery contained nine PDFs, three workbooks, one voice note and one nested ZIP containing twelve PDFs and a JSON file. Inspection covered PDF first-page text where available, image OCR signals, workbook tab names, and archive inventories. The voice note was inventoried without a transcript. Some historical media were omitted from the export. These limits affect any estimate of automatic completion.

Identifiable documents included invoices, packing lists, withdrawal paperwork, registration documents and stock or allocation workbooks. A photo can carry payment or invoice details. A packing list can carry actual bar weights. Neither the file type nor its presence settles the business action.

## Operations learned from the Q&A

A booked silver peti represents 30 kg nominal. A delivery allocation records the actual weight of every bar. For a long or short delivery the group discusses the net difference separately, including the delivery-day rate or carrying a short balance forward. A bare MCX rate sent after several bookings needs a booking reference. An all-date pending-delivery query needs ledger balances. Corrections, cancellations and proposals require the original booking and evidence for the change. These cases explain why interpreting individual messages in isolation misses work.

## Training verification

Six Orca roles and six OpenBot roles completed the two-bar exercise. The expected total is 59.7 kg against 60 kg nominal, a 0.3 kg shortfall. The exercise also asks about settlement choice and evidence for a payment screenshot. Six Rakazo workspaces received the same instructions. Its native training call returned “Connect a model to start a run.” The exercise checks one scenario, not overall platform quality.

Run `python Train-History.py` from this directory to repeat the raw and candidate classifications, chronological split and fixture assertions. The candidate is available for replay; the dedicated-number listener still runs the existing booking engine. Routing a real sale across every chat on that number requires the intended booking versus delivery context.

## Second replay of silver booking serials 140–157

The upgraded chronological parser reproduced 16 of 18 initial sales against their reported booking fields. It recovered 13 of the 15 prior misses. The score checks party, quantity, signed premium, initial MCX and fixed/pending split, date, metal and promised delivery where supplied. Later price fixes are separate events. This is a retrospective regression set used to develop these rules.

| Serial | Inbound evidence and result |
|---|---|
| 140, 141 | One message with two complete lines. Separate one-peti bookings for Bala Jetha at −3,200 and Nakoda at −3,300. |
| 142 | Earlier booking 134 establishes Grow More Bullion. Three peti at −3,250 with explicit MCX 159,101. |
| 143, 144, 153 | Original three passing bookings still pass. |
| 145, 146, 148 | Earlier booking 126 links the short name Om Bullion to Om Bullion Agra. The three new sales were 5, 10 and 20 peti. Later MCX fixes do not create more sales. |
| 147, 149 | An explicit MCX price fixes all two peti on 147. “MCX pending” leaves the one peti on 149 unfixed. |
| 150 | Two peti booked at −3,050. The following line in the same message fixes one at 159,387 and leaves one pending. |
| 151 | Human review. The first “Ananat bullion” order has no previously verified mapping to ANANT BULLION in the replay. |
| 152 | One additional peti. The immediately preceding receipt for 151 supplies the verified alias and quantity. The sender’s total of two reconciles with the existing one. This depends on 151 having been resolved. |
| 154 | The existing clarification asks about a new Usha booking at 152,038, obtains the signed premium of −2,500, then asks for quantity. The same sender answers one. Completion depends on the replies. |
| 155, 156 | The two-day delivery wording is preserved on 155. Earlier serial 104 links “Usha Jwels” to Usha Jewellers for 156. |
| 157 | Human review. The order specifies Thursday/Friday, which the parser preserves. The historical receipt says Thursday. There is no earlier instruction authorizing that narrowing. |

The code only activates the curated alias links after their earlier request and corroborating response appear in the stream. The score references are separate from the parser. Run python Test-Booking-Replay.py in this directory to repeat the 18-case check, the 52 existing fixtures and the context-failure tests. The live WhatsApp listener continues to use its installed engine.

## Installed Rust trial

The installed Windows builds for Orca and OpenBot and the Linux build in Rakazo now include the silver dictionary and conversation rules. The dedicated-number listener supplies up to four earlier turns from the same chat for quantity clarifications and cumulative orders. Trusted replies originate from the linked account. The parser requires matching sender, timing and content before using that evidence.

Run `python Test-Rust-Platforms.py` to replay the booking export against all three installed executables and test isolated ledger writes. All three scored 16/18 on the reviewed booking serials and 52/52 on the labeled fixtures. Serial 151 needs party identification. On serial 157 the engine preserves the sender's Thursday/Friday wording. The historical receipt narrowed it to Thursday.

The shared router also processed a synthetic sale at rule version 3 and PostgreSQL contained one row per platform after replaying the same message ID. Orca and OpenBot completed the native read-back. Rakazo's model run and unattended Google Sheets writes remain unverified.
