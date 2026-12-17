# Emerald Treasury designer handoff

Open `index.html` for all23 screens, deterministic design treatments for119 active fields and76 actions, actual SSR default controls, fixed screen anatomy, responsive rules, state behavior and source links. `BBDM-Emerald-Design-Handoff.pdf` is the exhaustive printable contract; `BBDM-Emerald-Responsive-Screen-Atlas.pdf` groups three actual device captures per screen once final evidence is available.

- `screen-contracts.json`: full design prescriptions plus separately evidenced current default UI and inherited business requirements.
- `design-tokens.json`: actual token values, fonts and icon aliases.
- `css-rule-index.json`: exact ordered selector/declaration/media index; preserve source cascade.
- `icons.html` / `icon-catalog.json`: actual regular Phosphor SVG components and mappings.
- `field-action-index.csv`: actual default controls/buttons extracted from new SSR route components, including CSS desktop/touch alternatives.
- `source/` + `MANIFEST.json`: frozen implementation source and SHA256 hashes.
- `fonts/` + license files: self-hosted Inter400/600/700 and font/icon licenses. Georgia is a system serif fallback.
- `LATEST-DECISIONS.md`: current cancellation/buyback/offset/advisory-payment decisions and provenance.
- `pdf-qa/`: every-page render report and contact sheets; visual sampling is structural, not every-word proofreading.

Gold Ledger uses the selected literal screen-anatomy source. All other screens extend that design system; there are no separately accepted high-fidelity screen references for them. Generated board crops have different proportions from native device screenshots. The artifacts do not claim literal pixel identity or user approval.

Implementation evidence is scoped: SSR proves default route renderability and source controls. Prescribed conditional states and production lifecycle behavior are design contracts, not proof of runtime completion. The demo has no durable backend, live trades, real authentication or real external document transmission. Owner/accountant/deployment decisions remain explicit rather than being silently filled by designer choices.
