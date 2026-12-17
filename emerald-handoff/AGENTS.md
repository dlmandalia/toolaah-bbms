# Prototype Instructions

Run the local server yourself and open the preview in the browser available to this environment. Do not give the user server-start instructions when you can run it.

Before making substantial visual changes, use the Product Design plugin's `get-context` skill when the visual source is unclear or no longer matches the current goal. When the user gives durable prototype-specific design feedback, preferences, or decisions, record them in `AGENTS.md`.

When implementing from a selected generated mock, treat that image as the source of truth for layout, component anatomy, density, spacing, color, typography, visible content, and hierarchy.

Build app UI in `src/`. Keep `.openai/hosting.json`, `worker/index.js`, `scripts/prepare-sites-build.mjs`, and `tests/sites-worker.test.mjs` intact so the same local prototype can be handed to Sites. Before a Sites handoff, run `npm run build` and `npm run test:sites`; the build must leave `dist/client/index.html`, `dist/server/index.js`, and `dist/.openai/hosting.json`.
# Emerald Treasury design handoff

Selected visual reference: ../design-exploration/assets/emerald-treasury-unified-sage.png. All responsive views use inline party summaries with child booking records. No iPad master/detail split. Sage booking headers and outlines apply at every viewport. Latest requirements: ../software-factory/00-SOURCE-AND-DECISIONS.md and 03-SCREEN-SPECIFICATION.md v1.3. Reference Rate naming supersedes MCX; manual balances are independent observations. Existing business gates G01–G10 are explicit, not invented policy. UI uses locally bundled OFL Inter and Cormorant Garamond. Mockup only; no real trades/authentication/integrations.
