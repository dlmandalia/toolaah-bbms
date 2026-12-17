# Emerald Treasury — current high-fidelity implementation specification

Status: implementation specification, 07 November 2026. This document describes the checked-in React prototype, not a production system or a visual acceptance certificate. Source files remain the authority when implementation changes after this snapshot.

## 1. Reference authority and scope

The accepted visual authority is design-exploration/assets/emerald-treasury-unified-sage.png and its binding interpretation in docs/REFERENCE-CONTRACT.md. The 1536 × 1024 board contains compressed conceptual phone, iPad and laptop app regions; its device resolution captions are not native screenshot dimensions. Comparison should normalize the app-region width and assess anatomy, density, palette, typography and visible information hierarchy. This specification does not claim pixel identity.

The accepted Emerald board directly depicts the Gold Ledger. Silver Ledger extends the same anatomy with silver-specific units and fixtures. Overview, Today, Reference Rate Pending, Delivery Dashboard, Received & Due, and the sixteen supporting flows extend the visual system using original operational layouts and business demonstrations. Their treatment is an implementation design extension, not an additional accepted high-fidelity source.

The implementation is the isolated emerald-reference Vite/React project. The older bbdm-prototype supplies operational source context but is not the current app shell or visual authority. No screenshot is used as the interactive interface. The app uses real Phosphor SVG icons.

## 2. Runtime structure and navigation

Entry: src/main.jsx mounts App and imports styles.css. App imports Ledger, PrimaryScreens, SupportScreens, TradeForms and FulfilmentScreens. Ledger and PrimaryScreens import their own CSS. Both global high-specificity refinements and component-local rules contribute to the final cascade; do not infer the final font or geometry from the first declaration in a stylesheet.

The selected route is the validated screen query parameter, for example ?screen=SCR-05. An absent or unrecognized route opens Gold Ledger. Navigation updates history with pushState, closes the workflow dialog and scrolls to the top. Browser back/forward reads the query parameter through popstate. There is no router service, authorization boundary or server-side record lookup.

Desktop has seven primary destinations: Overview, Today, Gold Ledger, Silver Ledger, Delivery Dashboard, MCX Pending and Received & Due. The MCX Pending navigation label remains as source terminology; its page title and rate entry use Reference Rate. The BBDM brand button opens the All workflows dialog. All 23 screen routes are available in that dialog, with meaningful text and icons. Screen IDs are omitted from ordinary product navigation.

At widths below 1100px, the horizontal primary navigation is replaced by five fixed destinations: Overview, Today, Ledger, Delivery and More. Gold/Silver controls appear above the ledger. Ledger is selected for either metal. More and the brand open the same dialog. On narrow phones a menu icon also opens it. Sign-in and recovery routes omit primary and bottom navigation.

The header business date defaults to 07 Nov 2026. A native date input overlays the formatted date label. Today consumes this shared businessDate and has no duplicate page date control. Other workflow forms retain their own local date fields and illustrative date defaults; the header is not a global historical query engine.

App keeps module containers mounted using hidden attributes. PrimaryScreens also keeps its five children mounted, preserving local edits while navigating during the session. Module branches may share internal component state; the prototype does not implement production record isolation. Refresh resets the demonstration.

## 3. Foundation tokens and typography

Global tokens in styles.css:

| Token | Value | Current role |
| --- | --- | --- |
| --emerald | #063d2c | Main emerald accents and links |
| --forest | #002e22 | Outer canvas / deepest forest |
| --paper | #f7f0e1 | Paper dialog surfaces |
| --ivory | #fffaf0 | Cards and light controls |
| --ink | #101a14 | Main text |
| --gold | #c8a45e | Fine rules and borders |
| --gold-bright | #f5d078 | Gold accent token |
| --sage | #e6efcf | Booking headers |
| --green-line | #91ac55 | Booking boundaries |
| --platinum | #c7d3ce | Silver/platinum token |
| --line | #d7d2bf | Neutral dividers |
| --muted | #3b453b | Secondary text |
| --danger | #dc1919 | Destructive accent |

Self-hosted Inter Latin weights 400, 600 and 700 are imported through @fontsource/inter. Body and controls inherit Inter, Arial, sans-serif. Font synthesis is disabled. Georgia, Times New Roman, serif is used for brand and major headings. Global h1/h2 have weight 700 and letter spacing -0.025em. Baseline h1 is 28px/1.2, h2 25px/1.2 and h3 18px. Numeric and strong text use tabular numerals where declared. INR uses en-IN grouping and two decimals; weight is displayed to three decimals followed by kg.

The page background combines a translucent warm radial highlight with a #f8f3e7 to #f4eedf linear gradient. The header combines a green radial highlight with #063e2c to #002e20. It has a 1px gold lower rule. The product appearance relies on these tonal surfaces, fine boundaries and gold highlights rather than large shadows or generic oversized metric cards.

Scoped primary screens use additional exact surface values: #faf5e9 sections, #d9cfb6 borders, #fbf6e9 to #f0e6d1 summary gradients, #e8e8db table headers, #ddeac6 to #eff2dd grouped party headers, and #91ad70 group boundaries. Positive balances below ₹1,00,000 use #f8e3db with #932f29 text; known zero uses #dbeadb with #22543c. These colors supplement the root tokens rather than replacing the accepted palette.

## 4. Shell dimensions and responsive rules

The body has margin 0 and a minimum width of 320px. Box sizing is border-box globally. App fills at least 100dvh. At 1600px and above, the app is capped at 1600px and centered with an outer forest shadow; workspace inline padding becomes 30px.

Desktop, 1100px and above:

- Header minimum height 90px, horizontal padding 24px, gap 24px. BBDM is 50px bold Georgia. Caption is 23px Georgia, with 24px padding after its left gold rule. Date is 17px, minimum height 40px.
- Primary nav minimum height 60px; item minimum height 44px, 17px text and 25px icons. The selected item has the brushed-gold gradient.
- Workspace padding is 26px top, 24px sides and 28px bottom.
- Ledger title band minimum height 78px, margin below 16px; its heading is 36px under the higher-specificity global .ledger refinement. Summary values are 26px, labels 16px; each summary cell has minimum width 148px and 12px × 15px padding.
- Ledger customer/purchase segment is 390px wide, minimum height 46px, 19px text. Ledger search height is 44px with 17px input text. Party rows have minimum height 56px; booking rows minimum height 54px. The high-specificity global .ledger rules override smaller component-local desktop defaults.
- Desktop ledger columns are minmax(250px,1.8fr), .75fr, .82fr, .82fr, .82fr, 1fr, 1.3fr, .8fr with 8px gaps. Child columns use .8fr, 1fr, .9fr, .9fr, .9fr, 1.12fr, 1.2fr, 1.4fr. Between 1100 and 1300px the party minimum is 220px and the title is 29px; some booking facts reduce to 15px.
- Ledger rows show 16px column text, 19px party names, 18px party facts, 17px booking/count/total text, 15px child labels and action text. Supplier heading is 34px. This is the current scale pass, not the earlier compact baseline.

Tablet, 600–1099px:

- Header minimum height 126px; padding 18px 22px 14px; brand 46px, route heading 34px; date 17px/minimum 38px.
- Desktop caption/nav disappear. Workspace starts at zero top padding for ledgers, with 18px sides; supporting workspace receives 16px top padding. Major body titles are hidden to avoid duplicating the header route name.
- Metal segments have minimum height 50px, text 22px and a 12px gap below. Ledger summary strip minimum height 100px, padding 16px 26px, labels 18px and values 28px through global .ledger selectors.
- Ledger party summary minimum height 88px. At 768–1099px it uses minmax(320px,1.8fr) plus three equal facts; party name is kept on one line. At 600–767px the party minimum is 240px, names 19px, fact values 16px and labels 12px.
- Tablet booking cards have sage header, visible booking date, four facts in one row, and three aligned actions. Current global scale rules give a 48px booking header, 24px ID, 19px date, 16px fact labels, 22px values and 20px action text.
- Fixed bottom navigation height is 80px; icons 30px and text 15px. Workspace bottom clearance is 100px.

Phone, at most 599px:

- Header minimum height 82px, padding 11px 16px 10px, brand 28px, route heading 22px. Date text 12px/minimum height 28px.
- Workspace horizontal padding 14px, bottom 82px. Metal controls minimum height 35px, 16px text. Bottom navigation height 61px; buttons minimum 50px, icons 22px and labels 11px.
- Ledger summary values 18px and labels 13px. Party names are 18px; an expanded party shows three quantity facts, while a collapsed party hides those facts. Cards show ID/status, date, nominal booked quantity and rate; desktop fact rows and tablet date are hidden.
- Focused booking actions remain inline. On phones a non-focused ledger booking hides its actions; tapping the booking ID toggles its focused action row. It exposes an accessible Actions for [booking] name and expanded state.
- Supporting shared data tables become labeled cards, with a sage row heading and 95px/.8fr versus 1.2fr label/value layout. Generic table scroll is removed for these phone cards. Shared form inputs are 16px and at least 44px high. Buttons are at least 36px high; this is the implementation size, not a claim that every target meets a 44px accessibility criterion.

Primary-screen breakpoints are additional to the shell:

- At 1150px and below, paired Today trade panels stack, party money rows reduce to three columns and summary values are 21px.
- At 1023px and below, primary tables become two-column labeled cards; the first cell spans both columns and forms remain in the parent group. Cards use 8px margins and a 1px #a6bb88 boundary. Primary money groups have three fact columns.
- At 650px and below, primary summary values are 18px and labels 12px, section titles 21px, body/cell text 14px, field labels 13px and editable inputs/selects/search 16px. Data-label text is 12px and cell minimum height 44px. Stage buttons form a two-column grid with minimum height 48px.
- At 480px and below, primary money facts use two columns and summary icons are hidden. Later typography overrides keep 18px summary values and 12px labels rather than the older smaller declarations earlier in primary.css.

## 5. Shared components, states and interaction semantics

Buttons are native buttons with default type button. Shared baseline: inline flex, 7px gap/radius, 1px green border, minimum height 34px, 5px 13px padding, 15px bold text and 20px line height. Primary/gold has #ffe39b to #d4a63f gradient and #d8ad51 border. Danger has #df1515 text and #f24636 border. Text buttons remove border emphasis. Hover brightens to 1.03 and adds a light shadow; active darkens to .94. Disabled controls use opacity .55 and a not-allowed cursor. Transition duration is .12s.

Selected nav/segments use gold; unselected controls use platinum/sage. Badges use 13px text, 18px line height, 2px 10px padding and a 16px radius. Gold/warning is pale gold, silver/neutral is #dbe5df, success is #bdeacb, error/danger is #ffd8d2. Text names supplement color.

Shared search is 36px high, a 1px #b9c2b8 border and 7px radius. Its input is 15px baseline. Shared fields stack a bold 14px label, 5px gap, 38px minimum input, 7px 10px padding and 6px radius. Read-only input fill is #e5e8df. Invalid fields have a 2px red border, error text and aria-invalid. Field help/error is linked through aria-describedby. Primary-screen fields are separately scoped, with 13px labels and a 34px baseline control.

Panels use 10px radius, 1px #cfcbb7 border and 14px 16px padding. Stack spacing is 16px; grid/form spacing is 12px. Primary sections use 8px radius, 14px vertical spacing, 10px 12px heading padding. Primary desktop tables use 14px body, 13px headings, 40px cell height and 6px 8px cell padding. Grouped party children remain directly below their parent; no side detail pane is used.

Focus has a visible 3px #165b3a outline, 3px offset and warm outer ring globally. Ledger buttons have a 3px brown outline; primary scoped controls use a 2px #976321 outline. The skip link becomes visible on focus. Native labels, form controls, tables with scoped column headers, aria-expanded party toggles and aria-pressed segments are used. Icons are decorative beside text and hidden from assistive technologies. The main workflow dialog uses native showModal/close and restores the remembered trigger focus. Toasts use role=status and a dismiss action; global messages expire after five seconds, while ledger feedback remains until dismissed or replaced.

Operational policy detail is generally collapsed under Operational details or Balance guidance. Errors and successful-save messages remain visible. Reduced-motion preference disables animation, transitions and smooth scrolling globally. The app uses light color-scheme only; there is no implemented dark theme.

## 6. Screen and action inventory

The following describes the active App route ownership. Alternative legacy branches still present inside components are not separate product routes.

| Route | Active surface and actions |
| --- | --- |
| SCR-01 Sign in | SupportScreens. Operator identifier and demo password, show/hide password, demo sign-in and recovery link. Both fields required by click validation. Sign-in opens Overview and explicitly reports that no authentication service is connected. |
| SCR-02 Account recovery | SupportScreens. External administrator recovery guidance, DEMO-RECOVER token, matching demo passwords of at least 12 characters. Preview clears the entered values and returns to sign-in; no credential is changed and no email is sent. |
| SCR-03 Overview | PrimaryScreens. Compact open-metal/rate summaries, delivery/pending summaries, receivable/received/due strip, two selected delivery examples and four stage shortcuts. All queue shortcuts open SCR-10; they do not pass a stage filter. Snapshot numbers are illustrative and independent of the queue fixtures. |
| SCR-04 Today | PrimaryScreens. Header date controls fixture availability. 07 Nov 2026 has Gold bought/sold 5/4kg, Silver bought/sold 120/90kg; money in/out ₹6.5/7 crore. Other dates show zero totals and empty lists. Supplier/customer metal filters are independent. Money movement has time, party, direction, mode/reference, amount and related trade. |
| SCR-05 Gold Ledger | Ledger. Desktop shows customer sales then supplier purchases; touch uses Customers/Purchases selection. Search matches party or booking. Expand/collapse party groups; select delivery/prepare receipt inline with date and positive pending quantity; preparation does not change confirmed totals. Edit rate inline; issued or confirmed records are read-only and direct to audited correction. Delete hides a row from this session with Undo; it is not production cancellation. |
| SCR-06 Silver Ledger | Same Ledger component with silver fixtures, /kg rates, and expandable peti disclosure: 1 peti = 30kg nominal. Actual weight remains a separate receipt/delivery fact. Booked, confirmed and pending quantities keep the same hierarchy. Null rates show pending. Metal switches preserve shared module state keyed by metal. |
| SCR-07 Booking | TradeForms. Nickname then explicit legal company, sale/purchase, metal, product/planned size, booking date, nominal kg, pricing method and notes. Reference Rate + signed premium calculates a preview net rate; Premium only saves an unfixed rate; Outright uses the agreed quote; Spot profile is gated. Save validates required identities/product/date, positive quantity and valid price; protected inputs disable save. New booking dispatches a local bbdm:booking-saved event and opens its metal ledger. |
| SCR-08 Delivery selection | TradeForms. Separate review surface for the G-1024 inline selection form. Date, positive nominal kg, note, planned unit equivalents and projected availability. Selection must not exceed original minus confirmed minus already selected. Save changes selected only, preserving confirmed nominal. |
| SCR-09 Reference Rate Pending | PrimaryScreens. Pending counts, CHINTAMANI party grouping, metal/search filters, two 30kg booking rows, signed premium -₹1,500/kg, rate and net-rate columns. Enter/Edit Rate opens an inline form. Native required/min validation plus rate >1,500 protects positive net rate. Save fixes the entire illustrative booking locally; this active route does not implement partial fixing. |
| SCR-10 Delivery Dashboard | PrimaryScreens. Stage counts/tabs, party/booking search, metal filter and expandable selected booking queue. Bar number allocation is local text entry. Pending advances to Create DO; Create DO requires every child allocation before moving to Ready to Send Email. Ready opens SCR-20 through Record matched receipt and never automatically completes. Completed is an independent fixture. Receipts, Documents and Confirm receipt links open supporting routes without binding a shared backend record. |
| SCR-11 Bar allocation | FulfilmentScreens. Three whole silver bars with exact text IDs 000701–000703, actual weights 29.900/29.950/30.050kg, brand and purity. Search, checkbox selection, oldest-available preview, reserve exactly two bars, intake link and reservation-conflict simulation. The conflict removes 000702 while preserving remaining selections. Production stock/concurrency claims are guidance, not a live reservation engine. |
| SCR-12 Stock import review | FulfilmentScreens. Supplier/purchase scope, logistics, file-name selection and pasted six-column structured rows: metal, text ID, positive actual kg, brand, purity, purchase reference. Validate rejects incomplete rows, wrong metal or duplicate IDs within the pasted batch. Commit is disabled after one preview commit. This is not file parsing, OCR or a check against durable inventory. Intake does not confirm supplier receipt. |
| SCR-13 Supplier request and receipt | FulfilmentScreens. Request positive nominal kg up to 100kg for the illustrative purchase, business date and note; update requested/unrequested previews. Attach supply filename, review intake and open explicit supplier receipt. A supplier DO remains expected supply and is not evidence of physical receipt. |
| SCR-14 Weight settlement | FulfilmentScreens. Customer/supplier register, 60kg nominal versus 59.850kg actual, 0.150kg difference. NOT_CHOSEN, CARRY_ALL, PRICE_ALL and PRICE_PART options; partial pricing has agreed kg/rate and money-handling/document-placement instructions. Priced + carried must equal .150kg, neither negative, positive rate when priced. Save is a preview, not a posted ledger movement. |
| SCR-15 Carried weight history | FulfilmentScreens. Separate relationship registers with .300kg illustrative open carry. Price a positive amount no greater than remaining source, at positive agreed rate; append preview history and reduce local available source. Apply to future physical trade is disabled under G03. Effective-dated signed opening/correction requires date and explanation and appends history instead of overwriting. |
| SCR-16 Received & Due | PrimaryScreens. Customer/supplier tabs, billed/received/manual-balance summaries, party search, All/Pending/Fully Settled filters, receipt history and explicit Record Receipt/Record Payment forms. Entry requires positive amount; optional reference and RTGS/NEFT/Bank Transfer/Cash mode. Save increments received/paid and appends history while leaving manual balance unchanged. Edit Balance accepts non-negative known balance and leaves receipt history unchanged. |
| SCR-17 Release payment review | FulfilmentScreens. UNKNOWN, KNOWN_SHORTFALL and PAID manual assessments scoped to illustrative delivery/source. Unknown needs no acknowledgment; known shortfall offers an optional dealer note without blocking release. Continue opens Documents. No party-wide debt inference, automatic Paid state or system payment gate is implemented. |
| SCR-18 Document centre | FulfilmentScreens. Draft DO then draft pro forma (DO prerequisite), external Tally tax invoice status, filename attachment and explicit signed-bill assessment. File plus review sets draft readiness. Live issue remains disabled by formula/template gates. Print calls browser print on the current draft view. Cancellation and receipt routes remain available. No actual document generation, upload storage, invoice issue or email. |
| SCR-19 Cancellation & trade offsets | FulfilmentScreens. Issued-document preview requires reason, pre-receipt state and accountant confirmation when external invoice exists; original version is retained in displayed cancellation history. Separate outstanding-only cancellation accepts 0<kg≤5 of original7/confirmed2 and preserves confirmed history. Separate buyback needs positive quantity/rate; explicit editable offset requires same legal company and Gold metal and must fit both outstanding scopes. Sale/buyback prices remain distinct; no stock/money movement is inferred. |
| SCR-20 Receipt confirmation | FulfilmentScreens. Client/supplier direction, pinned illustrative booking/portion, positive nominal scope, date and source reference. Customer max60kg; supplier max50kg. Known-bar mode requires nominal scope to equal selected eligible whole bars ×30kg. Nominal-only mode permits missing actual data with warning. Confirm is one-time; later matching whole-bar reconciliation preserves nominal and is separately one-time. Receipt direction and route entry do not automatically select the originating queue party. |
| SCR-21 Contacts | SupportScreens. Nickname → legal company → contacts hierarchy, company expansion, legal company draft and relationship selection. Nickname/legal name/identity reference required; existing seeded legal names trigger duplicate warning. Logistics review is a guidance toast. No actual contact data persistence or master administration. |
| SCR-22 Activity history | SupportScreens. Company/action/reference/date filters show a demo-applied message. Two fixed sample events expose actor, source, request/correlation ID, domain record and before/after nominal quantities. Linked booking opens Gold Ledger. Filters do not query or mutate an audit service. |
| SCR-23 Settings | SupportScreens. Single-operator deployment, password-change guidance, fake API key creation with name/future expiry/scope, dismissible one-time fake secret, masked metadata and local revocation. Formula/template readiness links Documents; backup status explicitly unconnected; activity and sign-out links. No real credential issuance, reauthentication, backup or restore. |

## 7. Business invariants represented in the prototype

Nominal booking, selected preparation, explicit confirmed receipt and actual physical weight are distinct concepts. Date passage, DO/pro forma preparation, a supplier packing list, an email-ready stage and stock intake must not confirm receipt. Original quantity/history remains visible through partial operations. Gold booking rates use INR/10g, Silver rates INR/kg; silver peti is 30kg nominal and actual bar weight is independent.

A legal company is the identity boundary; nickname is only a group label. Customer and supplier relationships and carried-weight registers stay separate. No automatic relationship netting is represented. Weight treatment can remain Not chosen with a visible warning; pricing and carry conserve the known magnitude. Money-handling instructions are not payment evidence.

Operational receipt/payment entries and manual remaining observations are independent. Payment assessment is advisory in phase one, including Unknown and known shortfalls; a missing assessment never implies Paid. The active primary manual-balance editor represents known non-negative values only. The dormant SupportScreens SCR-16 branch demonstrates Unknown/as-of/source fields, but App routes SCR-16 to PrimaryScreens, so that richer observation form is not the delivered active screen.

Outstanding-only cancellation preserves original and confirmed history. An external tax invoice adds an accountant-cancellation dependency before release. Buyback is a separate purchase at a separate agreed price; the explicit offset closes matched undelivered quantities only, supports partial/editable quantity and requires company/metal compatibility. Neither cancellation nor offset automatically adjusts money.

Production approval gaps referenced in the UI remain unresolved: G01/G02 formula units, tax and rounding; G03 future physical application of carried weight; G04 document templates and monetary placement; G05 bar identity/duplicate convention; G06 production API issuance/scopes/rotation; G07 deployment recovery/backup policy; G08 opening/cutover reconciliation. Visible preview controls do not settle these decisions.

## 8. Current limits and review boundaries

All values are illustrative. Snapshot totals intentionally retain source examples and are not a reconciled accounting book. Overview, delivery queue, ledger, receipt, weight and document examples use independent fixtures; navigating between them does not establish a transaction chain. In particular, SCR-20 confirmation does not update the primary SCR-10 queue's completed state, SCR-09 rate fixes do not update ledger fixtures, and SCR-16 entries do not alter queue money snapshots.

New booking drafts have a local event bridge into Ledger. App currently does not pass an onEdit callback to Ledger, so ledger Edit uses its inline net-rate editor rather than the full SCR-07 form. Protected/issued rate changes remain read-only with a correction link. Some alternate branches in TradeForms/SupportScreens/FulfilmentScreens are retained from earlier demos but are not the active route owners listed above.

There is no durable backend, authenticated session, real quote execution, payment allocation, stock lock, immutable audit store, email delivery, external invoice integration, parsing service or uploaded-file storage. File inputs retain filename text only. Browser print prints the current view; it does not create an approved issued package. Refresh resets state. The fake secret is visibly marked as fake.

Some control labels and summary figures remain source terminology or independent examples. Global CSS contains layered reference-scale adjustments; component-local defaults alone do not specify the final appearance. This document records those distinctions, including current compact target sizes, without treating them as proof of contrast, accessibility or viewport compliance.

Production build success confirms compilation only. The independent visual and interaction reports, normal screenshots and viewport evidence must be consulted separately for actual acceptance status, overflow, font legibility, keyboard/dialog behavior and source fidelity. No pixel-identical, production-ready or fully accessible claim is made here.

