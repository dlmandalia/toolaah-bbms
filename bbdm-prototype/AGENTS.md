# Prototype Instructions

Run the local server yourself and open the preview in the browser available to this environment. Do not give the user server-start instructions when you can run it.

Before making substantial visual changes, use the Product Design plugin's `get-context` skill when the visual source is unclear or no longer matches the current goal. When the user gives durable prototype-specific design feedback, preferences, or decisions, record them in `AGENTS.md`.

When implementing from a selected generated mock, treat that image as the source of truth for layout, component anatomy, density, spacing, color, typography, visible content, and hierarchy.

Build app UI in `src/`. Keep `.openai/hosting.json`, `worker/index.js`, `scripts/prepare-sites-build.mjs`, and `tests/sites-worker.test.mjs` intact so the same local prototype can be handed to Sites. Before a Sites handoff, run `npm run build` and `npm run test:sites`; the build must leave `dist/client/index.html`, `dist/server/index.js`, and `dist/.openai/hosting.json`.
# BBDM design baseline

Preserve all seven board-approved layouts, top navigation, summary placement, and party-to-booking trees. Build all screens using one shared token and component system. Samples illustrate layout; financial rules require separate validation. Changes use in-session demo data only.

User-approved update: each booking row in both Gold and Silver ledgers, sales and purchases, has a red delete action beside Edit, with in-session Undo.

Design exploration requested 7 Nov 2026: use installed UI UX Pro Max; preserve working workflows while proposing cleaner mobile-first alternatives for phone, iPad and laptop. Concepts and specification live in ../design-exploration; do not apply a concept to the working app until the user selects it.

Premium palette exploration: user wants richer colors and backgrounds appropriate to bullion and precious metals. Keep responsive behavior and existing ledger functions; palette selection remains pending.

User preferred Peacock Reserve among the premium color concepts. Explore similar jewel-tone shells with light readable ledger surfaces and precious-metal accents; further variants are proposals, not applied themes.

Selected visual direction: Emerald Treasury. iPad must visibly show indented child bookings beneath expanded party rows (G-1024 and G-1025 under PRITAM BULLION), with selected booking details alongside. A party summary alone is insufficient. Preserve child visibility across responsive layouts.

Correction superseding prior iPad master/detail guidance: user rejected the split iPad design. iPad must use the same inline party summary plus expanded sub-booking records as phone and laptop, with no persistent sidebar/detail pane. Use available width for labeled booking fields and inline actions; retain parent-child hierarchy and consistent navigation.

Cross-device visual rule: use the approved iPad sub-booking pale sage header and fine green outline consistently on phone booking cards and laptop expanded booking tables. Preserve the dark emerald shell, parchment data surfaces and gold actions; do not limit sage styling to iPad.
