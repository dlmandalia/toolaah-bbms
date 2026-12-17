# Architecture decisions

Version1.4 · Final handoff Q1–Q60. Confirmed business decisions below derive from references/handoff-qa-decisions.json; implementation mechanisms remain proposed until built/tested. Earlier conflicting engineering records are superseded by this reconciled baseline; historical package archives retain their provenance.

## ADR-001 — Modular monolith and Windows deployment

Status: PROPOSED ENGINEERING DEFAULT within confirmed Windows2019 VPS boundary.

Use TypeScript responsive UI/REST API/worker sharing domain services, PostgreSQL and private local files behind IIS HTTPS. Domain is later configuration, with certificate renewal required. Relational transactions keep entitlement, bars, receipts, silver, evidence and jobs consistent. Microservices/Redis/cloud-object-storage add unsupported scope. Kickoff must verify supported Windows2019-compatible versions and freeze exact layout, migration ownership, commands and per-slice write/test allowlists before parallel code work; do not assume Linux or managed hosting.

## ADR-002 — Original agreement, portions and physical receipt

Status: CONFIRMED BUSINESS CONSTRAINT; entity mechanics PROPOSED.

Keep bookings/planned units/dated selections/supplier requests/physical bars/receipt evidence distinct. Partial fixing conserves commercial quantity and supersedes parents. Nominal receipt may precede bar detail; later typed reconciliation adds no nominal effect. Explicit goods evidence alone completes received scope; documents/time/messages never do. Immutable originals and permanent evidence protect history; a single mutable booking/bar record would lose it.

## ADR-003 — Transactional exclusivity and durable retry

Status: PROPOSED ENGINEERING DEFAULT enforcing confirmed invariants.

Use deterministic booking/bar/account row locks, active allocation uniqueness, versions and permanent evidence uniqueness independent of principal/route/transport key. Save audit/internal-job/replay with business transaction; worker leases/retries retain identity/checksum/number. UI disabling or expiring replay alone cannot prevent concurrent or delayed duplicate effects. Outbox is internal dispatch only, no external communication/event-consumer engine.

## ADR-004 — Administrator, equal dealers and broad business keys

Status: CONFIRMED Q39–42/Q48–49; supersedes singleton-user/scoped-key/recovery-email defaults.

ADMIN creates/resets multiple equal-access dealers and controls settings/security/keys; API keys have all ordinary business operations, optional expiry and immediate revocation. Strong password/session/key hashes only, secure cookies/CSRF and rate limiting. ADMIN password changes in-app and protected local reset utility revoke sessions. Protected server file is configuration/hash reference, never readable password. No email reset or public registration. This supports requested administration without a configurable business-role system. API keys cannot administer credentials/users/settings.

## ADR-005 — Manual balances and advisory customer allowance

Status: CONFIRMED Q12–18/Q45; supersedes blocking-shortfall approval and signed-bill gate.

Company balances/payments remain manual and independent. Customer nickname allowance100000 default, editable; net signed company balances, missing0 in aggregate while visibly missing on company, no supplier allowance. Payment/balance/bill warnings never block processing or require approval. Preserve business validation and immutable document scope. No automatically inferred money ledger or approval command/table.

## ADR-006 — Delivery silver credit and later carry pricing

Status: CONFIRMED Q19–30; supersedes mixed shortage treatment and disabled physical carry application.

Shortage is PRICE_ALL or CARRY_ALL, no split. At physical excess, automatically absorb same-company/same-relationship credit first and price remainder, with pending rate warning allowed. Source-linked deterministic allocations/account locks prevent double consumption; signs remain positive party owes us. No next-booking entitlement change. Full/partial later pricing of existing carry remains supported separately. Placement current PF/later settlement, adjustment tax external Tally; manual balances unchanged. Customer/supplier examples and concurrent absorption/pricing are mandatory evidence.

## ADR-007 — Explicit commercial offset and protected cancellation

Status: CONFIRMED Q2–11.

Buyback is PURCHASE at agreed price; explicit same-issuer/company/metal full/partial offset closes only matched undelivered nominal scope, no physical/financial effect. Offset ordinary edits recompute both sides. Cancel outstanding booking scope with reverse-order dependency unwind, accountant tax-invoice confirmation before freeing documented bars, retained issued history and protected confirmed receipts. Unissued selection deletion has no user-facing change history. Exceptional issued/confirmed edits deferred to later SOP; do not invent a forced reversal workflow as the substitute.

## ADR-008 — Issuer snapshots and financial-year numbering

Status: CONFIRMED Q33–34/Q47/Q58.

Multiple own companies have independent DO/PF sequences per India financial year. Lock issuer/kind/FY counter; never reuse cancelled numbers. Same displayed number may exist under different issuers; reject mixed-issuer grouping. Issued snapshots/files retain original business/logo/template/rates/credit/pending amounts; settings apply only to new issues. Global number uniqueness or live settings lookup would violate these requirements.

## ADR-009 — Trade units and exact final rounding

Status: CONFIRMED Q31–32/Q46/Q50–54.

Spot both directions/metals is USD/troy ounce plus same-unit signed premium, manually entered USD/INR and duty INR/10g gold or INR/kg silver. Keep workbook constants32.12 and5000/155.5174 as versioned inputs. Reference plus premium and initial outright TDS-off remain. GST/TDS configurable with historical snapshots; adjustment tax external. Full Decimal precision, final nearest whole INR exact ties toward zero and separate roundOff; no premature per-line rounding. Kickoff fixtures must verify this rule rather than using default HALF_UP.

## ADR-010 — Manual backdated openings and historical time

Status: CONFIRMED Q37–38/Q59; supersedes historical migration rehearsal.

Start fresh with manually entered opening bookings/stock/balances, dates may be past. Retain effective date separately from server enteredAt/actor; silver company+relationship and who owes whom. Historical spreadsheet references are not imported history and cannot fabricate completion. UTC timestamps/Asia-Kolkata business dates, asOf/optional knowledge cutoff remain distinct.

## ADR-011 — Same-VPS backups and limited recovery claim

Status: CONFIRMED Q43–44/Q55–57.

Private local files and database backups only on same Windows VPS, seven-day retention/cleanup and last-success/error display. RPO15m/RTO4h targets require demonstrated recoverable same-server restore where backup storage survives. Total VPS/storage loss can lose both copies and has no promised recovery. No off-server destination authorized. Manifest/checksum/job/evidence reconciliation needed before retries; disclose costs at handover.

## Decision changes

Future changes identify affected Q decision/ADR/contracts, rationale, compatibility and verification. Confirmed business rules need explicit user instruction to change; implementation choices within these defaults are adopted by implementation owner. This document does not claim any ADR is deployed or verified.
