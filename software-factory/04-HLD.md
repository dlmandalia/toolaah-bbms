# High-level design

Status: proposed implementation design v1.4, 7 November 2026. Final Q1–Q60 in references/handoff-qa-decisions.json supersede older business behavior. This document describes software to build, not deployed software.

## Application and authority

Use one TypeScript modular monolith, responsive web UI, REST API, background worker and PostgreSQL. All clients invoke the same application services. The administrator creates multiple dealer accounts; dealers have equal business access. API keys grant all ordinary business operations by default, with optional expiry and immediate revocation. Passwords, users, key/security administration and settings require an ADMIN session; no API key can administer them. No public registration, customer portal, message sending, extraction engine, bank connection or live Tally connection is included.

The complete agreed phase one must work before handover. Engineering kickoff records supported Windows Server 2019-compatible framework/runtime/library versions, exact repository layout, migration owner and commands. The implementation agent must verify compatibility and supported versions then; this package does not pick unverified versions.

| Component | Responsibility |
|---|---|
| Identity/admin | ADMIN and DEALER accounts, hashed passwords/sessions/API keys, local admin reset, settings |
| Parties | Nickname → legal companies → contacts; required company trade-confirmation phone, shared numbers permitted |
| Own issuers | Multiple own legal companies, business details/logo and independent FY DO/PF counters |
| Trading | SALE/PURCHASE bookings, Reference/Outright/Spot, planned units, fixing lineage, cancellation and explicit offsets |
| Stock | Supplier requests/files/review, received and available facts, identity review and whole bars |
| Delivery | Dated selections, reservations, explicit nominal/physical receipt and reconciliation |
| Silver | Company+relationship accounts, shortage choice, automatic excess credit absorption, later carry pricing |
| Money | Independent manual payments/balances, signed nickname advisory allowance |
| Documents | Frozen DO/PF snapshots, worker jobs, private PDFs and later external signed bill |
| Operations | Audit, recovery, private local files and same-VPS backups/status |

## Deployment and recovery

Deploy on the user's dedicated Windows Server 2019 VPS with IIS HTTPS reverse proxy, application/API service, worker service and PostgreSQL. Domain/subdomain is supplied later as deployment configuration. Configure a certificate and monitored automatic renewal. Runtime services use separate least-privilege local identities; store secrets outside source and web roots. Persist documents/uploads in a private local filesystem directory outside IIS public roots. Download through authorized API streaming or expiring application grants; never expose permanent public filesystem URLs. No S3 or managed-cloud database is assumed.

Back up database and private documents automatically to a protected directory on the same VPS. Keep seven days, clean older backups automatically, and display last successful backup/error. Coordinate database recovery points, document manifests/checksums and durable job/evidence identities. Target RPO15 minutes/RTO4 hours applies only to recoverable same-server failure where that backup storage survives. A total VPS/storage loss can destroy live data and backups; this setup makes no recovery guarantee for that event. No separate backup destination is authorized. Rehearse supported recovery before handover and disclose costs. Production/test use separate databases/private directories/credentials; use synthetic test data.

## Commercial and physical separation

Each trade, supplier request/intake, delivery, stock/account record and document has an authoritative ownCompanyId. Nested commands derive and verify that context; reject mixed issuers in one group. A counterparty nickname contains distinct legal companies; shared phones do not merge companies or contacts. Company tradeConfirmationPhone is international + followed by 7–15 digits and is mandatory contact metadata, not a sending feature.

Booking records original commercial agreement and effective quantity. Planned units describe nominal denominations; bars describe actual stock. Keep original immutable creation snapshots, rate-fixing lineage and dated fulfilment portions. Remaining nominal = effective contracted quantity − signed confirmed nominal − explicit offset closure − cancelled outstanding quantity. Quantity available for selection also excludes outstanding selections/requests. Superseded fixing parents do not count twice. Actual kg never replaces nominal fulfilment.

Booking cancellation preserves original/confirmed history and affects outstanding quantity only. Before releasing unconfirmed selections/bars, unwind dependent steps in reverse order: accountant tax-invoice cancellation confirmation when applicable, dependent PF/DO cancellation, then reservation/selection release. Issued files/numbers remain historical. Unissued selection changes/removal need no user-facing change history. Confirmed receipts remain protected; exceptional issued/confirmed editing rules are deferred to the later SOP, not replaced by an invented mandatory reversal workflow.

A buyback is a separate PURCHASE at its agreed price. Explicit full/partial SALE–buyback offsets require same issuer, counterparty legal company and metal. Retain both prices/trades, label matched quantity Closed by offset, and leave unmatched scope open. An ordinary offset is directly editable under both booking locks. Offsets create no physical receipt, stock movement, weight movement or automatic money adjustment.

## Receipt and concurrency invariants

Receipt is an explicit identifiable event; attachment arrival, document issue, elapsed time and read/sent status never complete goods. Nominal-only receipt can precede physical details; keep actual weight unknown and visible warnings. Supplier nominal receipt identifies its requested portion. Optional typed sales delivery/selection shares identify a dated selected scope. Later physical reconciliation binds whole bars to the original nominal event and creates zero additional nominal effect.

Every mutation except authentication uses principal/operation Idempotency-Key with canonical request hash and persisted response. Permanent receipt evidence identity is independent of principal, route and retry key. Include issuer/company/direction and stable normalized confirmation/evidence scope; replay same canonical payload, conflict changed payload. Validate structured evidence, not inferred text. No confirmed bar can be received/reconciled twice.

Lock evidence claims first, then bookings, supplier portions, deliveries, receipt scopes, units/selections, bars, weight accounts and documents in deterministic UUID order. Revalidate current versions and all cross-record issuer/company/metal/logistics/quantity invariants under locks. Active-bar and active-selection uniqueness plus booking locks prevent duplicate claims and over-selection. Optimistic versions reject stale updates. Atomic business/evidence/weight/audit/job/replay commit precedes responses; no network/render calls inside transactions. Retry deadlocks boundedly with original identity.

## Silver settlement

Keep separate accounts by issuer, counterparty legal company and CUSTOMER/SUPPLIER. Positive signed kg means party owes us; negative means we owe party. Customer difference=actual−nominal; supplier difference=nominal−actual. Physical shortage is either PRICE_ALL or CARRY_ALL, never partly priced/partly carried. NOT_CHOSEN warns pending a shortage choice; receipt/processing can continue without fabricated postings.

Extra physical weight automatically absorbs available carried credit in the same company/relationship account before pricing the remainder. Customer old credit−1kg plus nominal30/actual30.5 consumes0.5 and leaves−0.5, no adjustment. Actual31.5 consumes1 and mandates pricing0.5. Supplier behavior mirrors this: earlier short receipt creates positive supplier obligation and later extra receipt consumes it. No cross-company, cross-relationship or cross-issuer consumption. Deterministic source allocations and account locks prevent repeated/concurrent consumption.

Dealer enters adjustment rate separately from original trade rate. A missing rate yields Weight pricing pending and an unresolved amount, never a processing block or invented zero. Place priced shortage or excess remainder on current pro forma or a separate later settlement. Record agreed adjustment only; its tax is handled externally in Tally. Full/partial later pricing of existing carry remains supported with explicit source allocations, capped by source capacity and same-direction net account balance. These rules are enabled phase one; there is no unresolved physical-application gate.

## Manual money and advisory readiness

Payments do not recalculate manually entered company balances. For customer nickname allowance, net signed company observations (DUE positive, CREDIT negative, SETTLED zero) under that nickname; missing balance contributes zero while remaining visibly missing on its company record. Default allowance INR100000 is editable per nickname. Warning is advisory; suppliers have no allowance warning. Missing payment, allowance excess or signed bill pending never requires an approval step and never blocks processing. Business validation still protects fixed price, grouping, physical scope and immutable document references.

## Pricing and documents

Reference Rate plus signed premium/discount and Spot are available for SALE/PURCHASE, GOLD/SILVER. Spot quote and premium are USD/troy ounce, premium added before conversion. Dealer enters USD/INR and duty per trade; last-entered FX is reusable/editable. Duty units are INR/10g gold and INR/kg silver. Preserve workbook constants32.12 and5000/155.5174 rather than silently substituting textbook constants. Trade GST/TDS settings start from supplied specification and remain versioned/configurable; first outright sale/purchase TDS is off.

Keep full Decimal precision through the whole calculation. Round final money to nearest whole INR, exact half ties toward zero; show round-off separately. No premature per-line rounding. Adjustment tax remains external.

DO precedes PF of the same frozen allocation scope. Transactionally reserve independent issuer+financial-year+kind numbers and allocation locks before rendering. Format DO/2026-27/0001 and PF/2026-27/0001; repeated text across different issuers is permitted by issuer-scoped uniqueness. Never reuse cancelled numbers. Snapshots retain issuer/client/logistics details, logo/template, input rates/taxes, exact/unrounded/rounded values, bar weights, credit usage, pending adjustment status, placement and source versions. Settings changes affect new documents only. Worker renders only saved snapshot and uses same job/number across crash retries; failed/cancelled jobs cannot unlock other live document scopes. Cancelled/replaced originals remain retrievable with linkage/checksums. External Tally invoice/signed bill may be attached later with advisory pending status.

## Opening and operational verification

Start fresh; no historical spreadsheet migration. Dealers manually enter backdated opening bookings, stock and company balances, retaining effective date separately from server enteredAt/actor. Opening silver states who owes whom with optional note. Historical queries use effective dates and optionally knowledge cutoff; do not present today's balance as a past observation.

Before handover demonstrate complete sale/purchase/API/UI scenarios, concurrency, retry/restart, multi-dealer/admin boundaries, issuer numbering, manual/advisory money, new silver examples, backdated openings, cancellation ordering and same-server restore. Initial latency targets remain proposed: ordinary interactions p95<2s at10 concurrent clients with50000 bookings/100000 bars, PDF≤30s for200 lines. Validate on the actual Windows VPS; no performance result is claimed here.
