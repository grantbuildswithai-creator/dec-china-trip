# December China Trip — Design Plan & Verification Checklist

> **Purpose:** Concise blueprint for the live December China Trip Hub (`https://grantbuildswithai.com/dec-china-trip/`) following Grant's global workflow standards (`AGENTS.md` + `DESIGN-PLAN.md` + `HANDOFF.md`).

---

## 1. Goal
Provide a calm, mobile-friendly, PIN-protected interactive trip hub and printable EN/ID **Kiddo Cards** for 8 family travellers across 6 cities (Xiamen, Fuzhou, Quanzhou, Guangzhou, Shenzhen, Hong Kong) from **Mon Dec 28, 2026 – Sat Jan 9, 2027**, while keeping all sensitive booking data strictly in private Google Drive.

## 2. Architecture, Tools & Costs
- **Single Source of Truth (Public Plan):** `docs/trip-data.json` (contains English + Bahasa Indonesia `*_id` fields).
- **Live Web App:** Static HTML/CSS/JS in `docs/index.html` hosted on **GitHub Pages** (`grantbuildswithai-creator/dec-china-trip`, `$0/mo`, auto-deploys ~30s after push to `main`).
- **README Sync Script:** `python scripts/sync_readme.py` regenerates the Day-by-Day and Booking Windows sections of `README.md` from `docs/trip-data.json`.
- **Private Logistics:** Google Drive folder `December China Trip` + Google Sheet `December China Trip - Itinerary & Bookings` (`$0/mo`, shared only with Grant & Sherly).

## 3. Key Risks & Guardrails
- **Accidental PII / Confirmation Leak (Public Repo):** Never commit PNRs, booking references, passport details, full legal names, plaintext family PIN, or ticket PDFs. Protected by `.gitignore` + pre-commit review.
- **EN / ID Drift:** Editing English itinerary fields in `docs/trip-data.json` without updating matching `*_id` fields breaks Mama & Papa's Indonesian view.
- **README / Site Drift:** Editing `docs/trip-data.json` without running `python scripts/sync_readme.py` leaves `README.md` out of sync.

## 4. What "Done" Looks Like (Verification Checklist)
Before pushing any itinerary or UI change to `main`, verify:
1. `docs/trip-data.json` is valid JSON and includes matching `*_id` updates for any changed English text.
2. `python scripts/sync_readme.py` runs cleanly with exit code `0` and updates `README.md`.
3. `git diff` contains **zero** confirmation numbers, PNRs, passport numbers, full legal names, or plaintext PINs.
4. `HANDOFF.md` reflects the latest date, hotel/booking status, and exact next actions.
5. After pushing to `main`, open `https://grantbuildswithai.com/dec-china-trip/` (after ~30s) and verify the PIN screen, EN/ID toggle, and updated day cards render with zero console errors.
