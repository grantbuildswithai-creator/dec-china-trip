# December China Trip — Session Handoff (`2026-12-05`)

This document summarizes the updates made during Grant & Sherly's planning session on **Dec 5, 2026**, so **Muse** (or any agent picking up the repo) has full context.

> ⚠️ **Public repo reminder:** Keep all confirmation numbers, booking references, passport details, and ticket PDFs in the private Google Drive folder only — never commit them here.

---

## 1. What Changed Today (`2026-12-05`)

1. **Shifted route & added Shenzhen (1 night):**
   - Tightened Xiamen (3n → **2n**) and Quanzhou (2n → **1n**), expanded Guangzhou (2n → **3n**), and added **Shenzhen (1n, Jan 5)** before Hong Kong (3n).
   - All intercity rail legs are now **morning (AM)** except **Quanzhou → Guangzhou on Sat Jan 2**, which is **afternoon (PM)**.
2. **Xiamen Tue Dec 29 finalized:**
   - **Dropped Gulangyu Island** and **dropped Xiamen University** (no Dec 15 ferry booking or Yujian mini-program needed).
   - Moved the south-coast walking cluster (**Bashi Market `八市` breakfast → Nanputuo Temple → Shapowei → DiDi to Baicheng Beach → Mountain-to-Sea Trail east → Zengcuoan Village**, with **Huaxin Road** as an optional maybe) onto **Tue Dec 29**.
3. **Xiamen hotel booked:**
   - **Xiamen Yilu Shuyuan Hotel** (`厦门一鹿书院酒店` / `厦门驿鹭舒苑酒店`, Zhongshan Rd / Siming — `福建省厦门市思明区恭公路13-2-2号`; verify exact address against the confirmation PDF in Drive).
4. **Recalculated 15-day booking windows (all China time):**
   - First booking drop is now **Wed Dec 16** (12306 rail, Xiamen → Fuzhou).
   - **Shenzhen → Hong Kong (Jan 6 AM, opens Wed Dec 23)** is now the onward-travel proof for the 240-hour visa-free transit.
5. **Added local transport plan, zero-backtracking route optimizations & stop time estimates (Dec 5):**
   - Group preference: **walking (≤ 30 min between stops), DiDi (2 standard cars 4+4 for 8), or Metro/MTR**.
   - Reordered **Fuzhou Wed Dec 30** (`West Lake → Sanfang Qixiang → Yushan/White Pagoda`), **Guangzhou Mon Jan 4** (`Shamian → Yongqing Fang → Lychee Bay → Liurong`), and **Xiamen Tue Dec 29** (Option B: `Bashi Market breakfast → Nanputuo → Shapowei lunch → 6–8 min DiDi to Baicheng Beach → Trail → Zengcuoan`; Grant wants to discuss Xiamen Dec 29 further later).
   - Added rough **time-at-each-stop estimates** across all 6 cities (open to review after Grant runs them by the family).
6. **Redesigned & synced private Google Sheet (`December China Trip - Itinerary & Bookings`):**
   - Added a new **`Overview`** dashboard tab (tab #1) with live KPI formulas (Days to Takeoff, Total Nights, Hotels Booked, Bookings Done, Travellers, Rooms), a 6-City Route table, and an Upcoming Deadlines box (flagging **Mon Dec 8 Hong Kong Peak Tram**).
   - Synced **`Itinerary`**, **`Bookings`** (preserving MF868 Agoda PNR, CX777, and Peak Tram Dec 8), **`Hotels`** (Xiamen booked, Shenzhen added, live Nights & USD totals), and **`Travellers`** (Room 1–4 pairs) with deep-teal headers, frozen rows, status dropdowns, and green/amber/blue conditional formatting pills.
7. **Launched live web app on GitHub Pages (`docs/`):**
   - Live URL: `https://grantbuildswithai.com/dec-china-trip/`
   - Source: [docs/index.html](docs/index.html) and [docs/assets/hero-china-trip.jpg](docs/assets/hero-china-trip.jpg) — interactive 6-city route & day cards, live booking countdowns, **Printable Kiddo Cards**, and a 4-room hotel budget estimator.
   - **Privacy & access:** Audited for zero private data (no PNRs, last names, passport numbers, or emails); protected by a **salted SHA-256 4-digit family PIN lock screen** (`noindex, nofollow` enabled; Grant/Sherly hold the PIN — never commit plaintext PIN to this public repo).

---

## 2. Current Verified Trip State (12 Nights · 6 Cities)

| Stop | Nights | Dates | Travel In | Hotel Status | 15-Day Rail Window |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Xiamen** (`厦门`) | 2 | Dec 28–29 | MF868 Arr 20:05 (Dec 28) | **Booked:** Xiamen Yilu Shuyuan Hotel | — |
| **Fuzhou** (`福州`) | 2 | Dec 30–31 (NYE) | **AM** train (Wed Dec 30) | **Booked:** Huayue Hotel Fuzhou (Nanmendou 60m) | **Wed Dec 16** |
| **Quanzhou** (`泉州`) | 1 | Jan 1 | **AM** train (Fri Jan 1) | **Booked:** Yanhuo Wenling Hotel (Food St) | **Fri Dec 18** |
| **Guangzhou** (`广州`) | 3 | Jan 2–4 | **PM** train (Sat Jan 2) | Unbooked (Beijing Rd / Yuexiu) | **Sat Dec 19** |
| **Shenzhen** (`深圳`) | 1 | Jan 5 | **AM** train (Tue Jan 5) | **Booked:** Hyatt Place Shenzhen Dongmen (Cat 1) | **Tue Dec 22** |
| **Hong Kong** (`香港`) | 3 | Jan 6–8 | **AM** train (Wed Jan 6) | Unbooked (Tsim Sha Tsui) | **Wed Dec 23** *(transit proof)* |

**Return flight:** Sat Jan 9, 2027, 09:15 — CX777 (HKG T1 → Jakarta CGK T3, arrives 13:20).

---

## 3. Single Source of Truth (`docs/trip-data.json` → Live Site & README)

- **Plan Source of Truth:** `docs/trip-data.json` (public plan only — zero private info; includes Bahasa Indonesia `*_id` fields for Mama & Papa's EN/ID toggle!)
- **Live site:** `https://grantbuildswithai.com/dec-china-trip/` (`docs/index.html` fetches `trip-data.json` dynamically!)
- **Sync `README.md`:** Run `python scripts/sync_readme.py` after editing `docs/trip-data.json`, then push to `main` (GitHub Pages auto-redeploys in ~30 seconds).
- **Private Logistics Source of Truth:** Google Sheet `December China Trip - Itinerary & Bookings` in the private Drive folder (holds PNRs, booking refs, paid costs, and full legal names).

---

## 4. Open Items for Next Session / Muse

- [ ] **Mon Dec 8 (in 3 days!):** Book **Hong Kong Peak Tram** timed return tickets for Thu Jan 7 (`https://webstore.thepeak.com.hk` — official webstore only).
- [ ] **Revisit Xiamen Tue Dec 29 pacing/order & stop duration estimates** after Grant runs them by the family (currently Option B: Bashi Market breakfast → Nanputuo → Shapowei lunch → DiDi to Baicheng → Trail → Zengcuoan, with Huaxin Rd as an optional maybe).
- [ ] **Book final 2 hotels** (Guangzhou 3n, Hong Kong 3n — Xiamen, Fuzhou, Quanzhou & Shenzhen are booked!) — record private confirmation numbers/prices in the Drive sheet and add confirmed Chinese hotel addresses to `docs/trip-data.json` (which auto-updates the **Kiddo Cards**, **Hotels** tab & `README.md`).
- [ ] **Pick exact train numbers** for the shifted dates — especially a **Sat Jan 2 PM** train for Quanzhou → Guangzhou (previous `D3319` was AM) and the Jan 5–6 Shenzhen legs.
- [ ] **Plan Shenzhen (Tue Jan 5):** pick hotel area (Futian Station gives a ~14-min HSR hop to HK West Kowloon on Jan 6 AM) and day sights (e.g., Huaqiangbei electronics, Shenzhen Bay Park, OCT Loft).
- [ ] **Decide Quanzhou Sat Jan 2 morning:** Old Town temple arc vs. Mount Qingyuan + West Lake Park before the afternoon train.
- [ ] **12306 prep:** complete passport registration & verification ahead of **Wed Dec 16**.
- [x] Enable **GitHub Pages** (`docs/`) — live & PIN-protected at `https://grantbuildswithai.com/dec-china-trip/`.
