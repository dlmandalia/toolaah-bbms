# Requirements to implementation and acceptance map

Version 1.4 · Q&A through Q60. Coverage planning, not implemented evidence. FR IDs refer 02, SCR IDs 03, T slices 08, AT IDs 09. Technical owners update contracts together; confirmed Q&A outranks historical contract/demo behaviour.

| Requirement | Screens | Technical ownership / slice | Acceptance |
|---|---|---|---|
| FR-01 Access | 01–02,23 | Identity/platform T01; equal dealers and local hashed-password reset | AT30,50,59 |
| FR-02 Legal companies | 07,21,23 | Parties/issuers T02; nickname companies and own issuers distinct | AT54,58,61 |
| FR-03 Bookings | 05–07 | Trading T04; original history; cancellation T11 and offset T12 | AT01,31,47,57 |
| FR-04 Fixing | 09 | Trading T04; fixing lineage | AT02–03 |
| FR-05 Calculations | 07,14,18,23 | Pricing T03; explicit Spot/FX/duty units and whole INR rounding | AT25–27,36–37,42,55–56 |
| FR-06 Inline edit/paste | 05–08 | Trading/UX T04,T06,T13 | AT01,05,30,47,49 |
| FR-07 Supplier intake | 12–13 | Purchasing T05 | AT23–24,32,50 |
| FR-08 Stock | 11–13 | Inventory T05,T06 | AT04,23–24,32–33,60 |
| FR-09 Selection | 08,10 | Delivery T06; unissued selection removal has no user-facing history | AT05,10,22,31,43,47 |
| FR-10 Reservation | 10–11 | Inventory/delivery T06,T10 | AT04–07,15–16 |
| FR-11 Manual money | 16,21 | Operations T07; signed company balances and customer nickname allowance | AT17–19,40,46,54 |
| FR-12 Advisory payment | 17–18 | Operations T07; advisory only, no approval/block | AT19–20,53–54 |
| FR-13 Weight settlement | 13–14 | Weight T08; all-priced/all-carried shortage and automatic extra credit absorption | AT08–09,13,34–37,55 |
| FR-14 Weight posting/credit | 15,20 | Weight/receipt T08,T09; physical credit use included phase one | AT10–14,33–41,44–45,55 |
| FR-15 DO/PF | 18,23 | Documents T10; issuer/type/FY independent sequences | AT02,06–07,27–28,37,51,56,58 |
| FR-16 External signed bill | 18 | Documents/files T11; pending warning, continue | AT48 |
| FR-17 API parity | All ordinary business screens; security admin 23 | API T02,T13; all business operations default, security login only | AT21,29–30,44,50,52,59 |
| FR-18 Client receipt | 20 | Delivery T09 | AT10–12,21–22,31,33–35,44,52 |
| FR-19 Supplier receipt | 13 | Purchasing/weight T05,T08,T09 | AT08,10–12,24,32–35,44,52,55 |
| FR-20 Cancellation/offset | 05–08,19 | Cancellation T11; buyback/offset T12 | AT14–16,47,51,57 |
| FR-21 Dashboards | 03–06,09–10,16 | Reporting/mobile T13 | AT17–19,22,31,46,49,54 |
| FR-22 Domain history | 22–23 | Audit across T01–T13; dealer/issuer attribution, no unissued selection-change history | AT11–12,29–30,44,47,51,57,59–60 |
| FR-23 Configuration/recovery | 01–02,23 | Platform/configuration T01–T03,T14; Windows Server 2019 and local seven-day backup | AT27,56,58–60 |
| FR-24 Future Tally | 16,23 | Future integration only; external adjustment tax instruction T08 | AT40; no live Tally integration acceptance |

## Current source coverage

Q2–11: cancellation, buyback/offset and deferred exceptional SOP → SCR05–08,19; AT16,47,51,57. Q12–18: advisory nickname allowance → SCR16–17,21; AT19–20,46,53–54. Q19–32: silver credit/shortage/excess, external adjustment tax and rounding → SCR14–15; AT08–09,13,34–40,45,55–56. Q33–36,47,58: issuer numbering, frozen templates and duplicate identity review → SCR11–12,18,23; AT23,27,51,58. Q37–44,48–49,55–59: fresh dated openings, administrator/equal dealers, all-business keys and Windows local recovery → SCR01–02,07,12,15–16,23; AT39,41,50,52,59–60. Q45 signed bill advisory → SCR18/AT48. Q46,50–54 pricing units/config → SCR07,23/AT25–26,42,56. Q60 and Contacts revision → all screen labels and SCR21/AT49,61.

The seven approved operational areas map to 23 screen contracts in 03. Selected Emerald sage structure governs visual adaptation; supporting screens are design-system extensions. The older offline demo/React arithmetic is not product authority. Full acceptance is required before handover; no smaller release. Closed Q&A policy decisions are implementation/configuration acceptance work, not gates awaiting the same approvals again. Preserve source/API/schema ownership and update actual operation IDs/table names with the technical contract owner rather than invent a second API.




