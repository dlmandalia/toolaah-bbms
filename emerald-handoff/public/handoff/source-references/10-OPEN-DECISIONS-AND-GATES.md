# Decisions and launch gates

Package version: 1.3 · latest source reconciliation establishes the rules below while preserving feature-specific unresolved decisions.

The following decisions or evidence are still needed for affected production features. Factory work can proceed elsewhere; do not invent missing business rules. Engineering defaults in HLD/LLD are proposed, not user-approved operating policies.

| Gate | Decision or evidence | Proposed treatment until resolved | Owner |
|---|---|---|---|
| G01 | Purchase spot profile input units, observed constants, duty units and worked examples | Preserve observed formulas in 06; isolate profiles; disable unapproved live issue | Dealer and accountant |
| G02 | Money/tax rounding and weight adjustment tax treatment | Show decimal breakdown and visible rounding; get sample invoice reconciliation before live issue | Accountant |
| G03 | Physically applying previous carried kg to a later trade: physical entitlement and invoice nominal treatment | Keep this future physical/invoice application in draft/preview and block its posting; recording carry and later pricing of existing carry remain supported | Dealer and accountant |
| G04 | Final DO/pro forma layout, business details, numbering and tax bill linkage | Use labelled draft samples; approve before actual release | Dealer and accountant |
| G05 | Bar identity uniqueness across suppliers/refineries, duplicate serial conventions | Immutable internal ID, exact active-claim uniqueness; flag suspected duplicate identity for review | Dealer |
| G06 | API key issuance, allowed scopes, expiry/rotation and network access settings | Document generic key authentication and resource polling; no external automation or messaging integration required | Deployment owner |
| G07 | Hosting, domain, recovery administrator/channel, retention, backup cost/targets | Implement configurable defaults; no public registration or unauthenticated reset | Deployment owner |
| G08 | Migration opening bookings, stock and weight balance cutover | No automatic historical completion; reconcile clean export, effective dates, sign translation and source links before live cutover | Dealer and accountant |
| G09 | Pure commercial booking cancellation versus a genuine client sell-back, including quantity/pricing consequences | Keep these distinct; no negative booking or silently inferred buy-back; resolve concrete cancellation examples before enabling the affected command | Dealer and accountant |
| G10 | Release assessment scope, source, freshness and changes requiring reassessment | Do not infer this delivery is paid or short from an unrelated or stale party-wide balance. Keep Unknown warning-only and explicit approval for a known shortfall; agree assessment examples before enabling an unconfirmed classifier | Dealer |

## Evidence required to close each gate

All gates below remain open until their named owner records a decision and evidence. A passing prototype demonstration does not close a gate. Record the decision date, owner, evidence reference, affected profile or command and acceptance result alongside the gate; retain superseded decisions.

| Gate | Concrete evidence or decision to record | Affected live capability |
|---|---|---|
| G01 | Worked gold and silver spot purchases identifying every input unit, duty basis, conversion constant and expected line total | Activation of each unapproved spot formula profile |
| G02 | Accountant-reconciled examples covering rounding boundaries, tax applicability and positive/negative priced weight adjustments | Financial issue using an unapproved rounding or adjustment-tax profile |
| G03 | A worked later trade showing how prior carried kg changes physical entitlement, nominal fulfilment and invoice lines, including reversal | Physical application of old carry to a future trade; later pricing of existing carry remains supported |
| G04 | Approved DO and pro forma samples, legal details, numbering rules and external tax-bill linkage | Actual document release using the relevant template |
| G05 | Supplier/refinery serial examples, including duplicate serials, with the agreed physical identity key | Final duplicate-identity resolution and stock cutover; internal bar allocation exclusivity remains mandatory |
| G06 | Recorded credential administrator, scope matrix, expiry/rotation choices and deployment access configuration | Production credential issuance and access configuration |
| G07 | Chosen hosting/recovery owner, retention and backup policy, cost acceptance and observed restore results | Production deployment and recovery readiness |
| G08 | Signed-off cutover export with reconciled bookings, physical stock, opening weight signs and quarantined ambiguities | Production migration/cutover |
| G09 | Examples for an untouched booking, a partly fulfilled booking and a protected issued booking, distinguishing cancellation, correction and sell-back; specify production Delete/Undo behaviour | Production commercial cancellation or restoration not already defined by confirmed correction rules |
| G10 | Examples for debt on another booking, an old money observation, partial payment for this delivery and Unknown; identify who records the assessment, its scope and invalidation rules | Automatic or manual assessment classification whose semantics are unconfirmed; existing explicit known-shortfall approval and Unknown warning rules remain required |

## Resolved decisions that must not be reopened by accident

Money balances manual in phase one, Tally later. Supplier weight balances required. One operating user with login, no user management. API-first product with generic API key access; external automation and communication are outside the product. Reference Rate naming throughout. Only explicit client receipt completes sales delivery; no next-day auto-completion. No Aadhaar collection. Actual bars remain in separate delivery details. Dealer chooses settlement. NOT_CHOSEN is permitted with receipt/DO warnings; nominal receipt may precede bar details. Reconciliation and late treatment never repeat nominal completion. Existing carry can be priced wholly/partly later with source-entry allocation; openings and corrections have effective dates. Outright sales and purchases use no TDS in the first implementation, configurable. Settlement money handling is instruction, not payment. No direct app Tally/bank integration. Original mock figures do not define money accounting.

## Confirmed operating boundaries and proposed engineering defaults

Unknown payment remains a visible warning; do not impose an unsupported mandatory acknowledgment or approval gate. Known-shortfall release requires an explicit dealer decision recorded through authorized API or UI. Explicit matched receipt may complete nominal quantity before physical bar details or weight treatment are known; retain actionable warnings and reconcile later. Partial receipt must identify an unambiguous nominal scope; when bar identities are known, retain those links. Do not guess disputed receipt or subdivide a physical bar without an agreed correction.

NOT_CHOSEN permits receipt and DO issuance but does not invent carry or priced postings. Missing physical details still block bar-specific documents. Monetary previews/readiness must identify unresolved adjustment components and must not label an incomplete amount as a final settled total. Changes to represented issued values follow correction/cancellation rules.

Preserve issued/cancelled history; proposed engineering mechanisms include reservation during document rendering, immutable IDs and version checks. These mechanisms enforce confirmed invariants without creating additional discretionary business approvals. The exact physical table count remains an engineering choice.
