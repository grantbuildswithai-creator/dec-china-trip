#!/usr/bin/env python3
"""
Generate the Day-by-Day Itinerary and Booking Windows sections in README.md
directly from docs/trip-data.json (Single Source of Truth).

Usage:
    python scripts/sync_readme.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "docs" / "trip-data.json"
README_PATH = ROOT / "README.md"

START_MARKER = "<!-- AUTO-GENERATED-ITINERARY:START -->"
END_MARKER = "<!-- AUTO-GENERATED-ITINERARY:END -->"


def build_markdown(data: dict) -> str:
    lines = ["## Day by day (synced from `docs/trip-data.json`)", ""]
    for c in data["cities"]:
        status = f"booked: {c['stay']}" if c.get("hotelBooked") else f"stay: {c['stay']}"
        lines.append(f"**{c['en']} ({c['zh']}) — {c['nights']} night{'s' if c['nights'] != 1 else ''} ({c['dates']}), {status}**")
        for d in c["days"]:
            items = " · ".join(d["items"])
            transport = f" *Getting around:* {d['transport']}" if d.get("transport") else ""
            lines.append(f"- **{d['date']}** ({d['travel']}) — **{d['title']}:** {items}{transport}")
        lines.append("")

    lines.append("## Booking windows (synced from `docs/trip-data.json`)")
    lines.append("")
    lines.append("| Booking | Opens | Notes / Channel |")
    lines.append("|---|---|---|")
    for b in data["bookings"]:
        lines.append(f"| {b['title']} | **{b['opens']}** | {b['time']} — {b['channel']} |")
    lines.append("")
    lines.append("*(Stop durations are rough estimates for a group of 8 — open to review with the family.)*")
    return "\n".join(lines)


def main():
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    readme = README_PATH.read_text(encoding="utf-8")
    generated = f"{START_MARKER}\n{build_markdown(data)}\n{END_MARKER}"

    if START_MARKER in readme and END_MARKER in readme:
        before = readme.split(START_MARKER)[0]
        after = readme.split(END_MARKER)[1]
        updated = before + generated + after
    else:
        raise SystemExit(
            f"Markers {START_MARKER} / {END_MARKER} not found in README.md."
        )

    README_PATH.write_text(updated, encoding="utf-8")
    print("Synced README.md from docs/trip-data.json successfully.")


if __name__ == "__main__":
    main()
