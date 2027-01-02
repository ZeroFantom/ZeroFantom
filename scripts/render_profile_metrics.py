#!/usr/bin/env python3
"""Render ZeroFantom's visible GitHub activity to a compact SVG.

Live mode uses GitHub's visible contribution calendar and PUBLIC owner-repository
count with the Actions GITHUB_TOKEN. No PAT, private repository list, or raw
personal records are fetched. --stdin accepts a previously verified snapshot
for offline testing or migration from the existing public contribution snake.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
from pathlib import Path
import sys
import urllib.request

USER = "ZeroFantom"
LEVEL = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2,
         "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}
PALETTE = ("#252136", "#453761", "#6d52a2", "#a381eb", "#74d8ca")
QUERY = """
query($login:String!) {
  user(login:$login) {
    repositories(privacy:PUBLIC,ownerAffiliations:[OWNER]) { totalCount }
    contributionsCollection {
      contributionCalendar {
        weeks { contributionDays { date contributionLevel } }
      }
    }
  }
}
"""


def github_snapshot() -> dict:
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("GH_TOKEN or GITHUB_TOKEN is required for live mode")
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json",
                 "User-Agent": "ZeroFantom-profile-visuals"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors"):
        # Keep any server-provided error details out of the committed SVG.
        raise RuntimeError("GitHub GraphQL returned errors; existing SVG left unchanged")
    user = payload["data"]["user"]
    if not user:
        raise RuntimeError("GitHub user unavailable")
    weeks = []
    for week in user["contributionsCollection"]["contributionCalendar"]["weeks"]:
        cells = [None] * 7
        for day in week["contributionDays"]:
            date = dt.date.fromisoformat(day["date"])
            row = (date.weekday() + 1) % 7  # Sunday through Saturday
            if cells[row] is not None:
                raise ValueError("duplicate calendar weekday")
            cells[row] = LEVEL[day["contributionLevel"]]
        weeks.append(cells)
    return {
        "weeks": weeks,
        "public_repos": user["repositories"]["totalCount"],
        "as_of": dt.datetime.now(dt.timezone.utc).date().isoformat(),
        "source": "GitHub GraphQL visible calendar + public owner repository count",
    }


def validate(data: dict) -> None:
    weeks = data["weeks"]
    if not isinstance(weeks, list) or not 1 <= len(weeks) <= 54:
        raise ValueError("calendar must have 1–54 weeks")
    if not all(isinstance(w, list) and len(w) == 7 for w in weeks):
        raise ValueError("calendar must have seven weekday rows")
    if any(v is not None and (type(v) is not int or v not in range(5))
           for week in weeks for v in week):
        raise ValueError("invalid GitHub contribution activity level")
    if type(data["public_repos"]) is not int or data["public_repos"] < 0:
        raise ValueError("invalid public repository count")
    dt.date.fromisoformat(data["as_of"])
    if not isinstance(data["source"], str) or not 1 <= len(data["source"]) <= 90:
        raise ValueError("missing or oversized data source label")


def statistics(weeks: list[list[int | None]]) -> tuple[int, int, int]:
    active_days = active_weeks = longest = run = 0
    for week in weeks:
        has_activity = False
        for value in week:
            if value is not None and value > 0:
                active_days += 1
                has_activity = True
                run += 1
                longest = max(longest, run)
            else:
                run = 0
        active_weeks += int(has_activity)
    return active_days, longest, active_weeks


def render(data: dict) -> str:
    validate(data)
    weeks = data["weeks"]
    days, streak, active_weeks = statistics(weeks)
    esc = html.escape
    source = esc(data["source"])
    as_of = esc(data["as_of"])
    pitch_x = min(16, 850 / len(weeks))
    pitch_y = 12.8
    graph_x = 74
    graph_y = 153
    cells = []
    for col, week in enumerate(weeks):
        for row, value in enumerate(week):
            if value is None:
                continue
            x, y = graph_x + col * pitch_x, graph_y + row * pitch_y
            cells.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{pitch_x - 2.4:.2f}" '
                         f'height="10.6" rx="2.1" fill="{PALETTE[value]}" '
                         'stroke="#e9ddff" stroke-opacity=".09" stroke-width=".6"/>')
    cards = []
    values = [
        ("PUBLIC REPOS", data["public_repos"], "Owned repos · public", "#b9a1f7"),
        ("ACTIVE DAYS", days, "Visible calendar", "#c5aafb"),
        ("BEST STREAK", streak, "Consecutive active days", "#e0c1ff"),
        ("ACTIVE WEEKS", active_weeks, "With activity", "#8adbd1"),
    ]
    for i, (label, value, note, tint) in enumerate(values):
        x = 26 + 229 * i
        cards.append(f'<g transform="translate({x} 49)">'
                     '<rect width="221" height="62" rx="9" fill="#171526" stroke="#48375d"/>'
                     f'<path d="M11 18v26" stroke="{tint}" stroke-width="2.8" stroke-linecap="round"/>'
                     f'<text x="21" y="16" font-size="9.5" letter-spacing="1.0" fill="#c0b5d3">{label}</text>'
                     f'<text x="21" y="44" font-size="25" font-weight="700" fill="{tint}">{value}</text>'
                     f'<text x="76" y="43" font-size="9.1" fill="#b9afca">{note}</text>'
                     '</g>')
    legend = []
    for i, color in enumerate(PALETTE):
        legend.append(f'<rect x="{787 + i*16}" y="260" width="12.5" height="10.5" rx="2" fill="{color}"/>')
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="288" viewBox="0 0 960 288" role="img" aria-labelledby="title description">\n'
        '<title id="title">ZeroFantom GitHub activity</title>'
        f'<desc id="description">{data["public_repos"]} owned public repositories; {days} active days, '
        f'{streak} consecutive active days at best and {active_weeks} active weeks in the visible calendar. '
        f'Snapshot {as_of}. Source: {source}.</desc>\n'
        '<defs><linearGradient id="background" x1="0" x2="1" y1="0" y2="1">'
        '<stop stop-color="#161025"/><stop offset="1" stop-color="#09161d"/></linearGradient>'
        '<linearGradient id="rail"><stop stop-color="#b9a1f7"/><stop offset="1" stop-color="#74d8ca"/></linearGradient>'
        '<radialGradient id="glow"><stop stop-color="#8f63ce" stop-opacity=".18"/><stop offset="1" stop-color="#8f63ce" stop-opacity="0"/></radialGradient>'
        '</defs>\n'
        '<rect x="1" y="1" width="958" height="286" rx="16" fill="url(#background)" stroke="#4a3b6b"/>'
        '<ellipse cx="820" cy="80" rx="120" ry="70" fill="url(#glow)"/>'
        '<g font-family="DejaVu Sans, Arial, sans-serif">'
        '<text x="26" y="28" font-size="18" font-weight="700" fill="#f3efff">GITHUB <tspan fill="#b9a1f7">ACTIVITY</tspan></text>'
        '<text x="934" y="28" text-anchor="end" font-size="11" font-weight="700" letter-spacing="1.2" fill="#8adbd1">ZEROFANTOM / PUBLIC VIEW</text>'
        '<path d="M26 39h908" stroke="url(#rail)" stroke-opacity=".7" stroke-width="1.4"/>'
        + "".join(cards) +
        '<text x="26" y="133" font-size="11" letter-spacing="1.4" font-weight="700" fill="#cdb6f8">CONTRIBUTION MAP</text>'
        f'<text x="934" y="133" text-anchor="end" font-size="10.5" fill="#bcb0d1">{len(weeks)} calendar weeks · older → newer</text>'
        '<g font-size="9.5" fill="#aba1bc">'
        '<text x="31" y="161">Sun</text><text x="31" y="187">Tue</text><text x="31" y="212">Thu</text><text x="31" y="238">Sat</text>'
        '</g>' + "".join(cells) +
        '<path d="M26 250h908" stroke="#4a3b6b" stroke-width="1"/>'
        f'<text x="26" y="267" font-size="9.5" fill="#bcb0d1">{source} · {as_of}</text>'
        '<text x="754" y="269" font-size="10" fill="#c4b8d5">Less</text>'
        + "".join(legend) +
        '<text x="934" y="269" text-anchor="end" font-size="10" fill="#c4b8d5">More</text>'
        '</g></svg>\n'
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stdin", action="store_true", help="read verified snapshot JSON from stdin")
    parser.add_argument("--output", default="assets/profile-activity.svg", help="output SVG, or - for stdout")
    args = parser.parse_args()
    data = json.load(sys.stdin) if args.stdin else github_snapshot()
    svg = render(data)
    if args.output == "-":
        sys.stdout.write(svg)
    else:
        path = Path(args.output)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(svg, encoding="utf-8")
    print("Validated visible calendar and rendered profile activity SVG", file=sys.stderr)


if __name__ == "__main__":
    main()
