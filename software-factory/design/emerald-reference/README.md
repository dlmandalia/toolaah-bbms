# BBDM Emerald Treasury

Selected Emerald design implemented across 23 screens using the installed UI/UX Pro Max skill and shared components. Real Phosphor SVG icons and locally bundled Inter fonts are included.

## Start

Run `npm ci`, then `npm run dev -- --host 127.0.0.1 --port 4175`. Open http://localhost:4175/?screen=SCR-05. The All workflows menu reaches every screen.

## Deliverables

- `handoff/index.html`: searchable designer contract and linked evidence.
- `handoff/BBDM-Emerald-Design-Handoff.pdf`: exhaustive specification.
- `handoff/BBDM-Emerald-Responsive-Screen-Atlas.pdf`: all 23 screens at phone, iPad and laptop sizes.
- `handoff/design-tokens.json`, `screen-contracts.json`, `field-action-index.csv`, SVG icons, licensed fonts, source snapshots and CSS geometry.
- `evidence/`: 69 screenshots, viewport measurements and browser interaction evidence.
- `reports/`: independent review and implementation reports.

## Verification

Run `node --test tests/*.test.mjs` and `npm run build`.

## Boundaries

This is a frontend design demonstration with illustrative, session-only state. Reload resets demo edits. No live authentication, payments, metal trades, email sending or production persistence is connected. The generated reference establishes anatomy and visual treatment; it is not a pixel-exact engineering source. Gold is directly reference-led; the other screens extend its shared design system. Outstanding business-owner decisions are explicitly separated from deterministic designer instructions in the handoff.
