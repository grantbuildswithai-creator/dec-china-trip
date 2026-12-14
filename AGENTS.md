# AGENTS.md — working brief for Muse (and any AI agent) on this trip

Read this first, then `docs/trip-data.json` (the single source of truth for the itinerary) and `handoff.md`.

## Source of Truth Architecture (Option 1 — adopted Dec 5, 2026)

1. **Plan Source of Truth → `docs/trip-data.json`** (public repo)
   - `docs/index.html` (live at `https://grantbuildswithai.com/dec-china-trip/`) loads directly from `docs/trip-data.json` — **never hand-edit itinerary text inside `docs/index.html`**.
   - After editing `docs/trip-data.json`, run `python scripts/sync_readme.py` to auto-sync the Day-by-Day and Booking Windows sections in `README.md`, then commit & push to `main` (GitHub Pages auto-redeploys in ~30s).
2. **Private Logistics Source of Truth → Google Sheet `December China Trip - Itinerary & Bookings`** (in private Drive folder)
   - Holds all private data: booking confirmations, Agoda/flight PNRs, passport details, paid hotel costs, and full traveller legal names. Never copy private data into this public repo.

## The project

- Family trip to China: **Mon Dec 28, 2026 – Sat Jan 9, 2027**, Xiamen → Fuzhou → Quanzhou → Guangzhou → Shenzhen → Hong Kong.
- Planned by **Grant Taylor** and **Sherly, his sister-in-law**. Sherly originated the sight lists and holds the flight details.
- **Party of 8:** Grant and his wife Silvy; Hannah (16) and Reid (15); Mama and Papa (72); sisters-in-law Sherly (48) and Dewi (44). Mama and Papa speak Mandarin but can't use technology — all bookings/apps/tickets are handled by Grant and Sherly, so anything Mama and Papa need must work on paper (hotel address cards in Chinese characters, printed day plans). Their Mandarin is the group's in-country language asset; the tech is not their job.
- **Group style:** nature, city highlights, shopping (mainly clothes and electronics; watches are the lowest priority and only Grant's interest — note only, never plan around them). Everyone walks well, including the 72-year-olds, so don't soften hikes/trails, **but keep point-to-point walks between sights ≤ 30 min** — prefer **DiDi** (1 **6-seat Express + 1 Express car** for airport/station transfers with luggage; 2 Express cars for sightseeing), **walking (≤ 30 min)**, or **Metro/MTR** when moving between areas. Food: inexpensive and local, no restrictions — default to street food/local restaurants, never plan fancy dining.
- **Entry basis — 240-hour visa-free transit (checked 2026-11-19):** Xiamen Gaoqi is one of the 65 designated ports; both US and Indonesian passports are eligible (Indonesia added Jun 12, 2025). Route Indonesia → China → Hong Kong (third region) qualifies; the 240h clock starts Dec 29 00:00 and expires Jan 8 00:00, so the Jan 6 exit is comfortably inside; Fujian and Guangdong (including Shenzhen) are both in the permitted area and cross-province travel is allowed. It is visa-free transit, not a visa issued on arrival — permission is granted at border inspection in Xiamen. Hard dependency: the **Futian → Hong Kong West Kowloon** train ticket (Jan 6 AM, ~10:00 — moved from PM by Sherly's Dec 9 cheat sheet) is the onward-ticket proof, so it must be bought when sales open **Dec 23**, before the Dec 28 flight, and carried (with the CX777 booking + all 6 hotel confirmations) at Jakarta check-in.
- Anchors (verified): MF868 (Xiamen Airlines) Jakarta Dec 28, 13:35 → Xiamen 20:05, direct, all 8 ticketed via Agoda; Futian → Hong Kong West Kowloon Jan 6 AM (~10:00, 14 min); depart Hong Kong Jan 9 at 09:15 on CX777 (Cathay Pacific), HKG T1 → Jakarta CGK T3, arrives 13:20, A330-300, Economy Light (Class V) — both legs recorded 2026-11-19. Booking refs/PNR live only in the Drive sheet, never in this repo. Travellers' full names (incl. Mama = Tanty Megawati, Papa = Sonny Setiawan, per the tickets) are in the sheet's Travellers tab.
- Night split (updated Dec 5, 2026): Xiamen 2 (Dec 28–29), Fuzhou 2 (Dec 30–31), Quanzhou 1 (Jan 1), Guangzhou 3 (Jan 2–4), Shenzhen 1 (Jan 5), Hong Kong 3 (Jan 6–8).
- Route order (updated Dec 9, 2026): Xiamen → Fuzhou (Dec 30 AM) → Quanzhou (Jan 1 AM) → Guangzhou (Jan 2 PM) → Shenzhen (Jan 5 AM ~08:30, Guangzhou East → Shenzhen Station) → Hong Kong (Jan 6 AM ~10:00, Futian → West Kowloon). Only PM leg: Quanzhou → Guangzhou. Specific train numbers still need to be picked/confirmed on 12306 when each window opens.

## Where things live

- **This repo** (`grantbuildswithai-creator/dec-china-trip`): the plan (`README.md`, `AGENTS.md`, `handoff.md`) plus the live GitHub Pages web app (`docs/index.html` + `docs/assets/hero-china-trip.jpg`, live at `https://grantbuildswithai.com/dec-china-trip/`, including printable **Kiddo Cards**). GitHub is where changes are tracked.
- **Google Drive folder "December China Trip"**: tickets, hotel confirmations, booking PDFs, and the redesigned private tracker sheet **`December China Trip - Itinerary & Bookings`** (`Overview` dashboard + `Itinerary`, `Bookings`, `Hotels`, `Travellers`) — the private logistics. Grant is sharing it with Sherly.
- **Chat:** Grant works on this trip with both Muse ("Christmas china trip" chat) and Antigravity — follow the Source of Truth workflow (`docs/trip-data.json` → `python scripts/sync_readme.py` → `handoff.md`, plus the private Drive sheet for bookings/PNRs).

## Hard rules

- **This repo is PUBLIC.** Never commit confirmation numbers, booking references, passport numbers/details, payment info, or ticket PDFs/images — in any file, commit, or branch. Plan-level facts only (cities, dates, times of travel already in the README). Sensitive details go to the Drive folder only.
- **WhatsApp is a relay, not a channel Muse can use.** Sherly sends things to Grant on WhatsApp; Grant forwards them into the chat; Muse drafts replies/documents and Grant sends them back himself. Never claim a message was sent to Sherly.
- **Don't invent bookings.** A slot stays blank / "not yet recorded" until Grant or Sherly supplies the real detail. No guessed flight numbers, hotel names, or confirmation codes.
- **Verify dates.** Check weekday/date arithmetic with a tool before writing a date into the plan.

## Update protocol

When Grant drops new material into the chat (a confirmation, a change from Sherly, a decision):

1. Extract the facts; flag anything that conflicts with `docs/trip-data.json` rather than silently overwriting.
2. **Plan changes (public):** Update `docs/trip-data.json` (single source of truth), run `python scripts/sync_readme.py` to regenerate `README.md`, and update `handoff.md` (plus this file's open threads if they change).
3. **Private booking details (PNRs, confirmations, paid totals):** Record in the private Google Sheet (`December China Trip - Itinerary & Bookings`) only — never commit them to this repo.
4. Commit with a clear message and push to `main` (GitHub Pages auto-redeploys `https://grantbuildswithai.com/dec-china-trip/` in ~30s).
5. Tell Grant what changed, briefly. If a reply to Sherly is needed, draft it ready to paste.

## Booking windows (updated Dec 9, 2026 — re-verify before acting)

China rail (12306) sells 15 days ahead, travel day counted. *(Gulangyu ferry dropped.)*

- Trains open: Xiamen→Fuzhou (Dec 30 AM) **Wed Dec 16** · Fuzhou→Quanzhou (Jan 1 AM) **Fri Dec 18** · Quanzhou→Guangzhou East (Jan 2 PM) **Sat Dec 19** · Guangzhou East→Shenzhen Station (Jan 5 ~08:30) **Tue Dec 22** · Futian→Hong Kong West Kowloon (Jan 6 AM ~10:00) **Wed Dec 23** (cross-border may differ — verify on 12306/MTR).
- South Putuo Temple (Xiamen, Dec 29): free timed reservation via WeChat mini-program (南普陀寺预约), 3–7 days ahead, all 8 passports → window **~Dec 22–26**.
- Peak Tram: **dropped Dec 8** — no booking. Hong Kong needs zero advance attraction tickets.
- Prep: 12306 passport registration/verification done ahead of Dec 16.

## Open threads

- Hotels: **all named** — Xiamen Yilu Shuyuan Hotel (Zhongshan Rd / Siming; Chinese per family docs Dec 9: 厦门一庐书院酒店（中山路步行街店）, 思明区故宫路13-2-2号 — still worth one glance at the booking PDF in Drive); Fuzhou Huayue Hotel (Nanmendou); Quanzhou Yanhuo Wenling Hotel (Food St); **Guangzhou SPLIT STAY (Dec 9): Jan 2 = Yuezhi Light Hotel** (near Guangzhou East, laundry night), **Jan 3–5 = Grand Hyatt Guangzhou** (Zhujiang New Town); Shenzhen Hyatt Place Dongmen; **Hong Kong Hyatt Centric Victoria Harbour** (North Point — replaces TST). Private confirmation numbers/costs go to the Drive sheet only.
- Train numbers: need exact trains for Dec 30 (~08:35), Jan 1 (~09:15), Jan 2 PM (~14:30), Jan 5 (~08:30), Jan 6 AM (~10:00 Futian → West Kowloon).
- Day plans: per Sherly's Dec 14 schedule summary, filed in `docs/trip-data.json` (Fudao Dec 30 PM, Gushan Dec 31 AM; Guangzhou Jan 4 shopping circuit; Shenzhen Jan 5 Huaqiangbei + JD.com parcels, no Luohu; Hong Kong = Peak sunset Jan 6, Mong Kok + Causeway Bay Jan 7, Lantau by Ngong Ping 360 + TST lights Jan 8).
- Flight details: both legs recorded (see anchors). Nothing outstanding; the CX777 document itself isn't on file, only its details.
- Master logistics doc (tickets/confirmations as they land): lives in Drive, not here.

## History (short)

- Nov 11, 2026: Sherly sent the itinerary via WhatsApp; reviewed and grouped by neighbourhood in chat; her order kept; hotel areas and night split set.
- Nov 12: Grant sent Sherly the grouped take. Gulangyu video check + recommendation given.
- Nov 13: Booking windows checked — nothing bookable yet; prep items identified.
- Nov 19: Repo and Drive folder created by Grant; this brief and the README committed as the starting record.
- Nov 23: Itinerary finalized (Gulangyu in, Qingyuan picked, Hong Kong plan set, TST base). Fujian order switched to geographic (D6522 / D6204 / G1609), then switched back to Fuzhou-first the same day with trains G1654 / D2301 / D3319.
- Dec 5: Updated route to add Shenzhen (Jan 5, 1 night) and shift travel dates (Xiamen 2n, Fuzhou 2n, Quanzhou 1n, Guangzhou 3n, Shenzhen 1n, HK 3n); Quanzhou→Guangzhou moved to Jan 2 PM, all other legs AM; dropped Gulangyu Island and Xiamen University; booked Xiamen Yilu Shuyuan Hotel; added Bashi Market breakfast + Shapowei (Huaxin Rd optional), Walk ≤30m / DiDi / Metro transport notes, zero-backtracking route optimizations, and rough stop durations; launched PIN-protected GitHub Pages site (`docs/` at `https://grantbuildswithai.com/dec-china-trip/`), adopted `docs/trip-data.json` + `scripts/sync_readme.py` as Single Source of Truth, redesigned the private Google Sheet (`Overview` dashboard + synced tabs), and added `handoff.md`.
- Dec 8: Grant's master itinerary (via WhatsApp, "official now") filed: all six hotels named (Grand Hyatt Guangzhou; Hyatt Centric Victoria Harbour North Point replaces TST base); Hong Kong rebuilt (Lantau/Big Buddha Jan 7 by Bus 23, Peak by Citybus 15 on Jan 8, A11 airport bus from North Point); **Peak Tram dropped**; Shenzhen → Hong Kong moved to Jan 6 PM (Futian → West Kowloon ~15:00); South Putuo Temple WeChat reservation added (window ~Dec 22–26); transport strategy = 2 DiDi 6-seaters for transfers; weekday labels corrected to the verified calendar.
- Dec 9: Sherly's 7-page cheat sheet (via WhatsApp) confirmed by Grant as the new correct version and folded in: Guangzhou split stay (Jan 2 Yuezhi Light Hotel laundry night; Grand Hyatt Jan 3–5); Futian → Hong Kong train moved to Jan 6 ~10:00 AM; Guangzhou → Shenzhen ~08:30 Jan 5 with Luohu + Shenzhen Bay Park on Jan 5; Hong Kong days reordered (Peak sunset Jan 6 via Austin MTR, Causeway Bay Jan 7 evening, Mong Kok + TST lights Jan 8); Xiamen Dec 29 restructured (no midday rest); DiDi rule = 1 × 6-seat + 1 × 4-seat for transfers; senior 70+/teen fare rules added; Xiamen hotel aligned to 一庐书院 / 故宫路 per both family docs.
- Dec 14: Sherly's 6-page schedule summary (via WhatsApp) confirmed by Grant as the correct version, superseding Dec 9, and folded in locally (push still pending — Dec 9 approval card died in a restart): Fudao moves to Dec 30 afternoon + Sanfang Qixiang dinner that evening; Dec 31 gains Gushan Cable Car / Yongquan Temple morning; Jan 2 dinner = Dim Sum #1 near Yuezhi; Jan 3 Yuexiu/Six Banyan + Onelink + Taikang Jewelry + Tao Tao Ju Dim Sum #2 (Shisanhang out); Jan 4 = wholesale shopping circuit (Leather City, Baima, Huimei, Kinbo, Fashion Tianhe) + Dim Sum #3; Jan 5 Luohu Commercial City out, JD.com parcel pickup + NAS testing at Hyatt Place; Hong Kong Jan 7/8 swap (Mong Kok Jan 7, Lantau Jan 8 by **Ngong Ping 360 cable car**, not Bus 23); included hotel breakfasts at Grand Hyatt/Hyatt Place/Hyatt Centric filed as written (booking-dependent, unconfirmed).
