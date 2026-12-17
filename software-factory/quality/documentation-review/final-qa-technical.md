# Final Q&A technical reconciliation

Status: completed specification reconciliation,7 November2026. Authority: all60 entries in references/handoff-qa-decisions.json, read in full. Earlier technical review findings/ledgers describe a superseded baseline; this report records the finalQ60 handoff.

## Changes

04-HLD,05-LLD,07-ADRs and08-plan were rewritten to remove obsolete normative rules rather than append an override paragraph. They now specify ADMIN plus multiple equal-access dealers, hashed credentials/local admin reset, all-business API keys and ADMIN-only security/settings; Windows2019/IIS HTTPS, private local files, same-VPS7day backups and limited recoverable-same-server RPO15m/RTO4h; multiple own issuers with independent FY DO/PF sequences; fresh manual/backdated openings; advisory nickname allowance/manual balances and later bill; editable commercial offsets; ordered outstanding cancellation and deferred exceptional edit SOP; all-price/all-carry shortage, automatic excess credit absorption, pending adjustment rates and external adjustment tax; final nearest-INR rounding with half ties toward zero; both-direction/metals Spot input units/manual FX/duty/workbook constants.

Generator was changed first and generated SQL/dictionary/OpenAPI rebuilt together. Final output: **42 entity tables,119 schemas,110 operations**.

Added/changed contract boundaries:

- ADMIN dealer creation/reset and authenticated password change; own-company ADMIN configuration; keys expose ALL_BUSINESS and optional/no expiry, no caller scope selection.
- ownCompanyId mandatory on authoritative trade/stock/account/document inputs/resources, issuer-scoped document numbering/lookup; mixed issuer scopes rejected by services.
- Company.tradeConfirmationPhone mandatory international+7–15digits; no unique-phone constraint, shared numbers permitted; metadata only.
- trade_offset persistence plus POST/PATCH /trade-offsets; no goods/stock/weight/money effect.
- opening_stock source and manual effectiveDate/enteredBy; physical bar has exactly one intake/opening origin; application_setting persists reusable manual FX/settings.
- customer nickname allowance result and default100000 editable allowance; missing0 aggregate, signed net, advisory only. ReleaseReadiness has no approval ID/required approval.
- weight_application now represents automatic source-linked settlement credit absorption, not a gated future command. Settlement input has treatment choice instead of arbitrary pricedKg split; output includes creditUsedKg/creditEffectSignedKg, pricingPending, external-tax marker and current-PF/later placement. POST /settlements/{id}/pricing-resolutions resolves pending rate without repeating receipt/credit effects.
- Removed public release-approval, email-reset, confirmed-receipt-correction and blocked-weight-application workflows. Protected confirmed history remains; no invented forced reversal workflow replaces deferred SOP.
- Calculation distinguishes entered input rate storage from derived values: unrestricted-length derived decimals, precision metadata≥90 significant digits and authoritative rawResult numerator/denominator. Do not round converted rates into input-rate SQL columns and read them back before multiplying. Raw input/profile/rational result retained in snapshot; final exact-rational tie decision avoids premature rounding.

## Preserved invariants

Original commercial snapshots/lineage and confirmed receipt history remain protected. Explicit nominal receipt can precede physical detail; later physical reconciliation never adds nominal completion. Permanent evidence uniqueness is independent of API key/dealer/route/retry, active bars cannot double allocate, and issuer/company/metal/logistics/nominal caps validate under deterministic transaction locks. Issued PDF snapshot/number/checksum remains immutable; settings changes affect new documents only. Counterparty CUSTOMER/SUPPLIER weight accounts and companies remain isolated. Manual money is never automatically derived.

## Verification

Ran generator and contracts/validate_contracts.py successfully. Structural regressions verify every JSON schema reference, operation uniqueness/path parameters, SQL FK existence and declaration order; ADMIN versus all-business access; absence of obsolete workflows; issuer/FY uniqueness; required phone format/shared compatibility; advisory/no-approval money; settlement treatment/credit/source links; external adjustment tax; pending-price route; receipt evidence/typed nominal mapping; stock exclusivity; dated openings; exact derived precision contract;7day same-server backup coverage. Independent reference fixtures assert half-tie rounding and supplied silver-credit/nickname examples. Earlier regeneration hash comparison was deterministic; final generator is standard-library only.

No PostgreSQL execution/migration verification, production API/UI build, Windows installation, browser test, document visual validation, certificate renewal check or restore drill was performed. Those are implementation/handover tasks in08 and deployment/WINDOWS-SERVER-HANDOFF.md. No web fetch, dependency version selection or production code build was requested/performed. Full VPS/storage loss remains outside the same-server recovery promise. Actual domain is later deployment configuration, not a software requirement gap.

## Ownership

Edited only04-HLD.md,05-LLD.md,07-ARCHITECTURE-DECISIONS.md,08-IMPLEMENTATION-PLAN.md, contracts/build_contracts.py,contracts/validate_contracts.py and generated contracts/schema.sql,entity-dictionary.md,openapi.json, plus this assigned report. Parent owns overall version/package/readers; other agents own business/screens/acceptance documents. Existing unrelated changes were preserved.
