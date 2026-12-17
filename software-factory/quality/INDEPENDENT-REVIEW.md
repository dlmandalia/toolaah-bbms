# Independent source reconciliation review

Revision 1.2 | 7 November 2026

Two specialists first reviewed the entire supplied consolidated v1.7 and older v0.1 specifications against the existing package. Product, supporting and technical revisions then incorporated the source findings and latest human decisions. A product specialist independently checked the revised supporting and technical artifacts.

## Source rules reconciled

Original commercial bookings retain dated fulfilment portions and derived remaining quantity. Incoming supplier requests precede packing lists and supplier DOs. Explicit nominal receipt can precede physical details; later reconciliation never repeats nominal completion. Unchosen treatment remains a warning; late posting, dated openings/corrections and later source-entry carry pricing are supported. Settlement handling is an instruction, not payment. Unknown money is warning-only; known shortfall retains explicit approval. Initial outright sales and purchases use no TDS. Source customer-credit signs are translated explicitly into the package's directional convention.

Latest human scope overrides older client-specific source modules. Active documents are API-first and client-agnostic; external interpretation, orchestration and communication remain outside the product. Historical sources and generation scripts are archived separately and were not executed.

## Review findings and closure

- T03 omitted purchase outright: corrected to sales and purchase outright.
- Nominal-only receipt could be duplicated with a new transport key: stable evidence identity now includes company, direction, explicit confirmation reference and scope, independently of credential/route/key. SQL uniqueness, payload-conflict handling and required API fields are specified.
- Gross source carry could be priced after opposite movements had offset it: pricing now checks both source capacity and signed net account obligation under account/source locks.
- FIFO stock timestamp differed across documents: aligned to confirmed physical receipt time, then stable ID; booking FIFO remains separate.
- An old PREPARING exception approval contradicted nominal-only receipt: removed.

The independent reviewer rechecked the four technical corrections and reported them closed. AT44–45 specify cross-key receipt deduplication and net-capacity pricing fixtures. Existing invariants retain bar exclusivity, booking capacity, physical reconciliation uniqueness, immutable issued documents and dependency-aware reversals.

## Verification boundary

This review checks requirements and reference-contract consistency. It does not establish executable migrations, real authentication, service transactions, database concurrency, financial correctness of production profiles, PDFs or production readiness. The affected-feature gates in10 remain open. Physical schema count and implementation defaults remain engineering choices.


## Revision 1.3 follow-up

A later targeted multi-agent review and supported corrections are recorded in [documentation review](documentation-review/README.md). The revision1.2 findings above remain historical evidence. Current structural counts and verification limits are in PACKAGE-VERIFICATION.md. The follow-up is not a claim of the full five-stage EGM pipeline or runtime acceptance.
