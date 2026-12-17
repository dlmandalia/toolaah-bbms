# Emerald Reference Rebuild Implementation Plan

> For agentic workers: use subagent-driven implementation, with independent review after every chunk.

Goal: reproduce the accepted Emerald Treasury app appearance and inline hierarchy across phone, iPad and laptop, then extend that verified design to all23 existing screens.

Architecture: new isolated emerald-reference Vite project. Reference-specific shell, ledger and shared controls; retain existing local domain demonstrations only behind matching visual surfaces. No styling from the rejected project.

Tech stack: React, CSS, Phosphor icons, self-hosted fonts, Vite. UI/UX Pro Max provides interaction/accessibility guidance; accepted image controls appearance.

Spec: emerald-reference/docs/REFERENCE-CONTRACT.md and design-exploration/assets/emerald-treasury-unified-sage.png.

## Global constraints

- Preserve accepted serif headings, emerald depth, warm parchment, brushed gold, sage booking headers and green grouping boundaries.
- No review toolbar, breadcrumb screen IDs, policy banners or generic large metric cards in normal product view.
- Laptop has compact title+metrics band and both customer/supplier sections; phone/iPad have slim Gold/Silver and customer/purchase segmented controls, compact inline sub-bookings, five bottom destinations.
- Real library icons on navigation, data facts, headings and actions. No emoji, custom-drawn icons or screenshot-as-interface.
- No silently changed business rules. Existing v1.3 plus latest cancellation/offset/advisory decisions remain functional authority. Source mock numbers are illustrative.
- Reports record actual findings, not assumed success. Build/overflow passes do not establish visual fidelity.
- Existing rejected project and reports remain untouched.

## Review focus

- At390,834,1440 compare normal product screenshots to the respective accepted app crop; no special export stylesheet.
- Compact UI must not hide touch/keyboard controls; use real labels and adequate hit targets without ballooning cards.
- Search, expand, metal/direction switches, Edit/Delete/Undo and form submission must work.
- No page-wide overflow at320,390,834,1194,1440; long names and money wrap or are disclosed.
- Deep links and back navigation preserve route/context; dialogs restore focus and prevent accidental destructive actions.

## Tasks and ownership

- [ ] C01 — Reference contract and geometry. Root writes binding contract; independent tester records crop/viewport caveat, icon inventory and acceptance checklist.
- [ ] C02 — Header/nav/typography/tokens. Root owns App.jsx, ui.jsx, styles.css. Tester checks three viewport screenshots.
- [ ] C03 — Gold ledger desktop. Ledger worker owns Ledger.jsx, ledger.css, ledger-data.js. Tester checks title/summary alignment, paired sales/purchases, table density, icons.
- [ ] C04 — Gold ledger touch. Same owner; tester checks phone/iPad inline bookings, compact cards, tabs and bottom nav.
- [ ] C05 — Silver ledger and actions. Same owner; tester verifies metal/direction switching, Edit/Delete/Undo and booked-vs-actual units.
- [ ] C06 — Overview and Today. Screen worker owns PrimaryScreens.jsx/primary.css; original approved operational placement with verified Emerald components. Tester checks navigation and date/filter actions.
- [ ] C07 — Delivery, pending rates and money. Same owner. Tester checks queue hierarchy, inline forms and manual balance independence.
- [ ] C08 — Supporting flows. Root ports existing local demonstrations and applies verified components; no generic rejected shell. Tester checks every route/form renders and samples major actions.
- [ ] C09 — Independent full visual review. Tester reports P0/P1/P2 with screenshot paths and exact failed criteria; implementers fix and recapture.
- [ ] C10 — Interaction/build review. Root drives browser tests, console, build and existing worker tests. Tester cross-checks reports.
- [ ] C11 — Documentation and evidence. Root produces accurate design reference, chunk reports, tests, comparison gallery and source package. No inherited false QA pass.
- [ ] C12 — Final normal-view check. No export-only navigation changes; preview survives. Final report separates verified matches, source extensions and limitations.

Each chunk has a report under emerald-reference/reports/, with owner, files, test evidence, findings and review status. Independent tester may reject any chunk. Small corrections stay in the same chunk until its review clears.
