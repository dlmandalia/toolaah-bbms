# Emerald Treasury design QA

final result: passed

Scope: responsive design and locally interactive mockup, not production acceptance.

## Comparison

Selected source: ../design-exploration/assets/emerald-treasury-unified-sage.png, a generated 1536×1024 board. Device labels are not pixel-native screenshots. Compare normalized app-content crops, excluding presentation background, peacock ornament and frames. Evidence: qa/comparison-phone.png, comparison-ipad.png, comparison-laptop.png and comparison-booking-detail.png; latest screenshots: evidence/hifi-{device}-SCR-05.png. First company expanded, selected Emerald theme.

The complete design expands the board into 23 operational screens with native-size targets, labelled original/selected/confirmed quantities and lifecycle provenance. It is a responsive implementation design rather than a pixel-identical image reproduction. Reference Rate replaces MCX. Manual observations replace illustrative billed-minus-received arithmetic. See handoff/LATEST-DECISIONS.md for current cancellation, offset and advisory payment precedence.

## Resolved findings

- P1: tablet children remain inline. Same party accordion and nested booking records on phone/iPad; comparison tables on laptop. No master/detail sidebar.
- P2: sage consistency fixed: #E4EFCF booking headers and #8EA85C grouping borders across devices.
- P2: native outset border on party button removed; summary is semantic and full width.
- P2: desktop now stacks Sales and Purchases with separate headings and Add actions. Touch retains relationship tabs and Gold/Silver switching.
- P2: fixed navigation covered long exported screenshots. Atlas-only navigation now follows the full document; interactive navigation remains fixed with reserved content space.
- P2: cross-screen edit state retained in one component per workflow family. Ledger Edit opens the matching record and Save preserves its identifier.
- P2: document breakpoints, dimensions and conditional requirements reconciled: phone320–599, tablet600–1199, laptop1200+; buttons48touch/44desktop; fields48. Missing opening/correction fields added.

## Required visual surfaces

- Typography: self-hosted Inter400/600/700 and Cormorant Garamond600/700 branding. Sizes and line heights are measured. No missing-glyph boxes in reviewed renders. Units explicit; financial values use tabular figures.
- Layout: horizontal gutters16/24/32. All23 screens measured at390,834,1440. Additional all23 width checks at320 and1194 landscape showed no page-wide horizontal overflow. Forms grow with content.
- Tokens: Emerald#123C32, Forest#092A24, Parchment#F5F1E7, Gold#C8A45E and shared sage. Red reserved for destructive/error controls. Flat operational surfaces and restrained gold controls deliberately replace presentation-board textures.
- Assets: real Phosphor icons. No operational photo assets. The board peacock is presentation decoration, not an app control or supplied production logo. BBDM is branded typography.
- Copy: original, selected and confirmed nominal quantities and actual weight distinguished. Manual balances are independent. Illustrative transactions labelled. Latest business decisions have explicit provenance.

## Verified local samples

Gold/Silver Delete and Undo restore sample bookings. Edit/Save preserves record context. Fixing10kg of30kg leaves20kg pending. A ₹1,00,000 receipt leaves the independent ₹73,987.50 observation unchanged. Zero selection shows a field error. Nominal-only receipt confirms once; later reconciliation preserves nominal. Offset2kg edited to1kg updates outstanding while retaining both prices. Known shortfall is advisory with Continue enabled. Generic loading/empty/error/offline/stale/saving/success specimens render. Browser warning/error log was empty during final review. Production build passes.

## Limits

No real authentication, database, upload, document generation, integration or accounting is implemented. Secondary commands may be readiness previews. Cross-family state is illustrative. Production validation, concurrency and real-device keyboard, assistive technology and zoom acceptance remain implementation work. Feature-specific template, rounding, identity, credentials, hosting and migration evidence remains explicit. No unresolved P0/P1/P2 remains within this design-handoff scope.
