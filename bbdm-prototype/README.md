# BBDM interactive skins

Seven board-approved mockups implemented together using shared React components, design tokens and table styles.

## Open
Local preview: http://localhost:4173/ (server started by Codex).

Run later with `npm install` then `npm run dev -- --port 4173`. Build: `npm run build`. Packaging checks: `npm run test:sites`.

## Shared foundation
- src/common.jsx: icons, buttons, badges, summary cards, search, INR display.
- src/styles.css: common colors, typography, spacing, dense tables and responsive layouts.
- src/App.jsx: navigation, date, notifications, booking dialog, session screen state.
- Screen modules: Overview, Today, Ledgers (Gold/Silver), Delivery, Rates, Payments.

See BUILD-PLAN.md for parallel ownership and design-qa.md for verification.

## Prototype limits
Uses illustrative session-only data. Reload resets edits. Booking dialog stores a separate session list; it does not post into ledgers. Date changes review context, not fixture history. Actions simulate workflow; no live trading, payment, email or external integrations. Financial rules and cross-screen reconciliation remain future implementation work.
