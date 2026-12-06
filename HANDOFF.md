# December China Trip — Session Handoff (`2026-12-06`)

This document summarizes the latest verified trip state as of **Dec 6, 2026**, so **Muse** or any AI coding agent picking up the repo has exact, up-to-date context.

> ⚠️ **Public repo reminder:** Keep all confirmation numbers, booking references, passport details, full legal names, and ticket PDFs in the private Google Drive folder only — never commit them here.

---

## 1. Latest Updates (`2026-12-06`)

1. **4 of 6 Hotels Now Booked** (added Fuzhou, Quanzhou, and Shenzhen on Dec 6):
   - **Xiamen (Dec 28–29):** Xiamen Yilu Shuyuan Hotel (`厦门一鹿书院酒店`)
   - **Fuzhou (Dec 30–31):** Huayue Hotel Fuzhou (`华悦酒店 · 南门兜地铁站 60m`)
   - **Quanzhou (Jan 1):** Yanhuo Wenling Hotel (`烟火温陵酒店 · 古城美食街`)
   - **Shenzhen (Jan 5):** Hyatt Place Shenzhen Dongmen (`深圳东门凯悦嘉轩酒店 · 老街站H口`, Cat 1)
   - Remaining 2 unbooked: **Guangzhou (3n, Jan 2–4)** and **Hong Kong (3n, Jan 6–8)**.
2. **Xiamen Arrival Updated for New Xiang'an International Airport:**
   - Updated Mon Dec 28 arrival for the new Xiamen Xiang'an Airport (~45–60m via 2 DiDis), added Metro Line 3 → Line 1 backup, and documented the no-luggage-metro-transfer rule (default 2 DiDis with suitcases).
3. **Repo Standardized to Global Agent Rules (`2026-12-06`):**
   - Removed travellers' full legal names from public `AGENTS.md`, added `CLAUDE.md` pointer, `DESIGN-PLAN.md` (with verification checklist), `.gitignore` safety net, and standardized `HANDOFF.md` casing.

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

- [ ] **Mon Dec 8 (in 2 days!):** Book **Hong Kong Peak Tram** timed return tickets for Thu Jan 7 (`https://webstore.thepeak.com.hk` — official webstore only).
- [ ] **Revisit Xiamen Tue Dec 29 pacing/order & stop duration estimates** after Grant runs them by the family (currently Option B: Bashi Market breakfast → Nanputuo → Shapowei lunch → DiDi to Baicheng → Trail → Zengcuoan, with Huaxin Rd as an optional maybe).
- [ ] **Book final 2 hotels** (Guangzhou 3n, Hong Kong 3n — Xiamen, Fuzhou, Quanzhou & Shenzhen are booked!) — record private confirmation numbers/prices in the Drive sheet and add confirmed Chinese hotel addresses to `docs/trip-data.json` (which auto-updates the **Kiddo Cards**, **Hotels** tab & `README.md`).
- [ ] **Pick exact train numbers** for the shifted dates — especially a **Sat Jan 2 PM** train for Quanzhou → Guangzhou (previous `D3319` was AM) and the Jan 5–6 Shenzhen legs.
- [ ] **Confirm Shenzhen (Tue Jan 5) sights** around Hyatt Place Dongmen (Huaqiangbei electronics, Dongmen Pedestrian Street, Shenzhen Bay Park sunset walk).
- [ ] **Decide Quanzhou Sat Jan 2 morning:** Old Town temple arc vs. Mount Qingyuan + West Lake Park before the afternoon train.
- [ ] **12306 prep:** complete passport registration & verification ahead of **Wed Dec 16**.
- [x] Enable **GitHub Pages** (`docs/`) — live & PIN-protected at `https://grantbuildswithai.com/dec-china-trip/`.
