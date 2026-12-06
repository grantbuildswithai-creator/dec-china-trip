# AGENTS.md — working brief for Muse (and any AI agent) on this trip

Read this first, then `docs/trip-data.json` (the single source of truth for the itinerary), `DESIGN-PLAN.md`, and `HANDOFF.md`.

## Source of Truth Architecture (Option 1 — adopted Dec 5, 2026)

1. **Plan Source of Truth → `docs/trip-data.json`** (public repo)
   - `docs/index.html` (live at `https://grantbuildswithai.com/dec-china-trip/`) loads directly from `docs/trip-data.json` — **never hand-edit itinerary text inside `docs/index.html`**.
   - **Bilingual (EN / ID):** `docs/trip-data.json` includes Bahasa Indonesia fields (`*_id` and `pocketSpots[].id`) for Mama & Papa (toggled via the top-right EN/ID flag button). When editing English itinerary text, update the matching `*_id` fields too!
   - After editing `docs/trip-data.json`, run `python scripts/sync_readme.py` to auto-sync the Day-by-Day and Booking Windows sections in `README.md`, then commit & push to `main` (GitHub Pages auto-redeploys in ~30s).
2. **Private Logistics Source of Truth → Google Sheet `December China Trip - Itinerary & Bookings`** (in private Drive folder)
   - Holds all private data: booking confirmations, Agoda/flight PNRs, passport details, paid hotel costs, and full traveller legal names. Never copy private data into this public repo.

## The project

- Family trip to China: **Mon Dec 28, 2026 – Sat Jan 9, 2027**, Xiamen → Fuzhou → Quanzhou → Guangzhou → Shenzhen → Hong Kong.
- Planned by **Grant Taylor** and **Sherly, his sister-in-law**. Sherly originated the sight lists and holds the flight details.
- **Party of 8:** Grant and his wife Silvy; Hannah (16) and Reid (15); Mama and Papa (72); sisters-in-law Sherly (48) and Dewi (44). Mama and Papa speak Mandarin but can't use technology — all bookings/apps/tickets are handled by Grant and Sherly, so anything Mama and Papa need must work on paper (hotel address cards in Chinese characters, printed day plans). Their Mandarin is the group's in-country language asset; the tech is not their job.
- **Group style:** nature, city highlights, shopping (mainly clothes and electronics; watches are the lowest priority and only Grant's interest — note only, never plan around them). Everyone walks well, including the 72-year-olds, so don't soften hikes/trails, **but keep point-to-point walks between sights ≤ 30 min** — prefer **DiDi** (2 standard cars 4+4 for 8 people), **walking (≤ 30 min)**, or **Metro/MTR** when moving between areas. **With luggage (airport & rail station transfers):** default to **2 DiDis** (2 taxis/Uber in HK) — avoid metro transfers or long metro rides with suitcases. Food: inexpensive and local, no restrictions — default to street food/local restaurants, never plan fancy dining.
- **Entry basis — 240-hour visa-free transit (checked 2026-11-19; airport transition Dec 24, 2026):** Xiamen transitions civilian flights from Gaoqi to the new **Xiamen Xiang'an International Airport (`厦门翔安国际机场`)** on **Dec 24, 2026** (4 days before arrival — verify port handover notice & terminal before flying). Both US and Indonesian passports are eligible (Indonesia added Jun 12, 2025). Route Indonesia → China → Hong Kong (third region) qualifies; the 240h clock starts Dec 29 00:00 and expires Jan 8 00:00, so the Jan 6 exit is comfortably inside; Fujian and Guangdong (including Shenzhen) are both in the permitted area and cross-province travel is allowed. It is visa-free transit, not a visa issued on arrival — permission is granted at border inspection in Xiamen. Hard dependency: the **Shenzhen → Hong Kong** train ticket (Jan 6 AM) is now the onward-ticket proof, so it must be bought when sales open **Dec 23**, before the Dec 28 flight, and carried (with the CX777 booking) at Jakarta check-in.
- Anchors (verified): MF868 (Xiamen Airlines) Jakarta Dec 28, 13:35 → Xiamen 20:05, direct, all 8 ticketed via Agoda; Shenzhen → Hong Kong Jan 6 AM; depart Hong Kong Jan 9 at 09:15 on CX777 (Cathay Pacific), HKG T1 → Jakarta CGK T3, arrives 13:20, A330-300, Economy Light (Class V) — both legs recorded 2026-11-19. Booking refs, PNRs, and travellers' full legal names live only in the private Drive sheet's Travellers tab, never in this repo.
- Night split (updated Dec 5, 2026): Xiamen 2 (Dec 28–29), Fuzhou 2 (Dec 30–31), Quanzhou 1 (Jan 1), Guangzhou 3 (Jan 2–4), Shenzhen 1 (Jan 5), Hong Kong 3 (Jan 6–8).
- Route order (updated Dec 5, 2026): Xiamen → Fuzhou (Dec 30 AM) → Quanzhou (Jan 1 AM) → Guangzhou (Jan 2 PM) → Shenzhen (Jan 5 AM) → Hong Kong (Jan 6 AM). All intercity legs are AM except Quanzhou → Guangzhou (PM). Specific train numbers for the shifted dates and new Shenzhen legs still need to be picked/confirmed on 12306.

## Where things live

- **This repo** (`grantbuildswithai-creator/dec-china-trip`): the plan (`README.md`, `AGENTS.md`, `DESIGN-PLAN.md`, `HANDOFF.md`) plus the live GitHub Pages web app (`docs/index.html` + `docs/assets/hero-china-trip.jpg`, live at `https://grantbuildswithai.com/dec-china-trip/`, including printable **Kiddo Cards**). *(Intentional exception to the global `grantindo74-arch` family/personal default: hosted publicly on `grantbuildswithai-creator` so GitHub Pages serves the PIN-protected trip hub on `grantbuildswithai.com`.)*
- **Google Drive folder "December China Trip"**: tickets, hotel confirmations, booking PDFs, and the redesigned private tracker sheet **`December China Trip - Itinerary & Bookings`** (`Overview` dashboard + `Itinerary`, `Bookings`, `Hotels`, `Travellers`) — the private logistics. Grant is sharing it with Sherly.
- **Chat:** Grant works on this trip with both Muse ("Christmas china trip" chat) and Antigravity — follow the Source of Truth workflow (`docs/trip-data.json` → `python scripts/sync_readme.py` → `HANDOFF.md`, plus the private Drive sheet for bookings/PNRs).

## Hard rules

- **This repo is PUBLIC.** Never commit confirmation numbers, booking references, passport numbers/details, payment info, or ticket PDFs/images — in any file, commit, or branch. Plan-level facts only (cities, dates, times of travel already in the README). Sensitive details go to the Drive folder only.
- **WhatsApp is a relay, not a channel Muse can use.** Sherly sends things to Grant on WhatsApp; Grant forwards them into the chat; Muse drafts replies/documents and Grant sends them back himself. Never claim a message was sent to Sherly.
- **Don't invent bookings.** A slot stays blank / "not yet recorded" until Grant or Sherly supplies the real detail. No guessed flight numbers, hotel names, or confirmation codes.
- **Verify dates.** Check weekday/date arithmetic with a tool before writing a date into the plan.

## Update protocol

When Grant drops new material into the chat (a confirmation, a change from Sherly, a decision):

1. Extract the facts; flag anything that conflicts with `docs/trip-data.json` rather than silently overwriting.
2. **Plan changes (public):** Update `docs/trip-data.json` (single source of truth), run `python scripts/sync_readme.py` to regenerate `README.md`, and update `HANDOFF.md` (plus this file's open threads if they change).
3. **Private booking details (PNRs, confirmations, paid totals):** Record in the private Google Sheet (`December China Trip - Itinerary & Bookings`) only — never commit them to this repo.
4. Commit with a clear message and push to `main` (GitHub Pages auto-redeploys `https://grantbuildswithai.com/dec-china-trip/` in ~30s).
5. Tell Grant what changed, briefly. If a reply to Sherly is needed, draft it ready to paste.

## Booking windows (updated Dec 5, 2026 — re-verify before acting)

China rail (12306) sells 15 days ahead, travel day counted. *(Gulangyu ferry dropped.)*

- Trains open: Xiamen→Fuzhou (Dec 30 AM) **Wed Dec 16** · Fuzhou→Quanzhou (Jan 1 AM) **Fri Dec 18** · Quanzhou→Guangzhou (Jan 2 PM) **Sat Dec 19** · Guangzhou→Shenzhen (Jan 5 AM) **Tue Dec 22** · Shenzhen→Hong Kong (Jan 6 AM) **Wed Dec 23** (cross-border may differ — verify on 12306/MTR).
- Prep: 12306 passport registration/verification done ahead of Dec 16.

## Open threads

- Hotels: **4 of 6 booked:**
  - **Xiamen:** Xiamen Yilu Shuyuan Hotel (Zhongshan Rd / Siming; `厦门一鹿书院酒店`, `福建省厦门市思明区恭公路13-2-2号`).
  - **Fuzhou (booked Dec 6):** Huayue Hotel Fuzhou (Nanmendou Stn 60m; `华悦酒店(福州三坊七巷南门兜地铁站店)`, `福州市鼓楼区八一七中路11号君临盛世茶亭华商楼6层`).
  - **Quanzhou (booked Dec 6):** Yanhuo Wenling Hotel (`烟火温陵酒店(泉州古城美食街店)`, `泉州市鲤城区美食街69号3层`, on Ancient City Food Street).
  - **Shenzhen (booked Dec 6):** Hyatt Place Shenzhen Dongmen (World of Hyatt Cat 1; `深圳东门凯悦嘉轩酒店`, `深圳市罗湖区建设路3018号（地铁老街站H出口）` — direct Metro Line 3 to Huaqiangbei 6m & Futian HSR 12–14m).
  - Remaining 2 cities unbooked: Guangzhou (3n), Hong Kong (3n). Verify exact addresses against booking PDFs in Drive.
- Train numbers: need exact AM trains for Dec 30, Jan 1, Jan 5, Jan 6 and a **PM** train for Jan 2 Quanzhou→Guangzhou.
- Sights to trim/add: Xiamen Tue Dec 29 is now set (Gulangyu dropped; south-coast cluster moved to Dec 29); Quanzhou is 1.5 days (Jan 1 PM + Jan 2 AM); Guangzhou gained a full day (3 nights); Shenzhen (Jan 5) needs sights picked.
- Flight details: both legs recorded (see anchors). Nothing outstanding; the CX777 document itself isn't on file, only its details.
- Master logistics doc (tickets/confirmations as they land): lives in Drive, not here.

## History (short)

- Nov 11, 2026: Sherly sent the itinerary via WhatsApp; reviewed and grouped by neighbourhood in chat; her order kept; hotel areas and night split set.
- Nov 12: Grant sent Sherly the grouped take. Gulangyu video check + recommendation given.
- Nov 13: Booking windows checked — nothing bookable yet; prep items identified.
- Nov 19: Repo and Drive folder created by Grant; this brief and the README committed as the starting record.
- Nov 23: Itinerary finalized (Gulangyu in, Qingyuan picked, Hong Kong plan set, TST base). Fujian order switched to geographic (D6522 / D6204 / G1609), then switched back to Fuzhou-first the same day with trains G1654 / D2301 / D3319.
- Dec 5: Updated route to add Shenzhen (Jan 5, 1 night) and shift travel dates (Xiamen 2n, Fuzhou 2n, Quanzhou 1n, Guangzhou 3n, Shenzhen 1n, HK 3n); Quanzhou→Guangzhou moved to Jan 2 PM, all other legs AM; dropped Gulangyu Island and Xiamen University; booked Xiamen Yilu Shuyuan Hotel; added Bashi Market breakfast + Shapowei (Huaxin Rd optional), Walk ≤30m / DiDi / Metro transport notes, zero-backtracking route optimizations, and rough stop durations; launched PIN-protected GitHub Pages site (`docs/` at `https://grantbuildswithai.com/dec-china-trip/`), adopted `docs/trip-data.json` + `scripts/sync_readme.py` as Single Source of Truth, redesigned the private Google Sheet (`Overview` dashboard + synced tabs), and added `HANDOFF.md`.
- Dec 6: Booked Fuzhou (Huayue Hotel), Quanzhou (Yanhuo Wenling Hotel), and Shenzhen (Hyatt Place Shenzhen Dongmen) hotels; updated Mon Dec 28 arrival for new Xiamen Xiang'an Airport + Metro Line 3 → Line 1 backup; standardized repo to global agent rules (removed full legal names from public `AGENTS.md`, added `CLAUDE.md`, `DESIGN-PLAN.md`, `.gitignore`, and refreshed `HANDOFF.md`).
