"""Refresh the profile's public repository dashboard using the GitHub REST API."""
import json
import os
import sys
from collections import Counter
from datetime import datetime, timezone
from html import escape
from http.client import HTTPException
from pathlib import Path
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

API = "https://api.github.com/users/BYDiii-Hashmanii"
OUTPUT = Path(__file__).resolve().parents[1] / "assets/github-insights.svg"
COLORS = ("#38BDF8", "#2DD4BF", "#818CF8", "#FBBF24", "#F472B6", "#94A3B8")


def fetch(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-insights"}
    if token := os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def repositories():
    expected = fetch(API)["public_repos"]
    records = {}
    page = 1
    while True:
        batch = fetch(f"{API}/repos?type=owner&sort=full_name&per_page=100&page={page}")
        if not isinstance(batch, list):
            raise ValueError("Unexpected repositories response")
        for repo in batch:
            language = repo["language"]
            if repo["private"] is not False or repo["id"] in records:
                raise ValueError("Unexpected private or duplicate repository")
            if language is not None and (not isinstance(language, str) or not language.strip()):
                raise ValueError("Invalid language entry")
            records[repo["id"]] = language
        if len(batch) < 100:
            break
        page += 1
    if not records or len(records) != expected:
        raise ValueError("Empty or incomplete public repository list")
    return list(records.values())


def render(languages, date):
    counts = Counter(lang for lang in languages if lang)
    ranked = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0].casefold()))
    if len(ranked) > 6:
        ranked = ranked[:5] + [("Other", sum(n for _, n in ranked[5:]))]
    detected = sum(counts.values())
    metrics = [
        ("Public repositories", len(languages)),
        ("Jupyter Notebook", counts["Jupyter Notebook"]),
        ("With a primary language", detected),
    ]
    parts = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 412" role="img">
  <title>Public GitHub repository overview and primary languages</title>
  <rect width="1200" height="412" rx="20" fill="#0D1117"/>
  <path d="M490 36V338 M40 355H1160" stroke="#303C4C" stroke-width="2"/>
  <g font-family="Segoe UI,Arial,sans-serif" fill="#F0F6FC" font-size="22">
    <g font-size="28" font-weight="600">
      <text x="42" y="59">Repository Overview</text>
      <text x="532" y="59">Primary Repository Languages</text>
    </g>''']
    for index, (label, count) in enumerate(metrics):
        y = 86 + index * 86
        parts.append(f'''    <rect x="40" y="{y}" width="410" height="72" rx="10" fill="#161B22"/>
    <text x="58" y="{y+44}">{label}</text>
    <text x="430" y="{y+47}" text-anchor="end" font-size="33" font-weight="700" fill="{COLORS[index]}">{count}</text>''')
    for index, (label, count) in enumerate(ranked):
        y = 109 + index * 42
        width = 310 * count / detected
        fit = ' textLength="231" lengthAdjust="spacingAndGlyphs"' if len(label) > 19 else ""
        parts.append(f'''    <text x="532" y="{y}"{fit}>{escape(label)}</text>
    <rect x="778" y="{y-13}" width="310" height="11" rx="5" fill="#222D3D"/>
    <rect x="778" y="{y-13}" width="{width:.2f}" height="11" rx="5" fill="{COLORS[index]}"/>
    <text x="1158" y="{y}" text-anchor="end">{count}</text>''')
    if not detected:
        parts.append('    <text x="532" y="135">No primary languages detected</text>')
    parts.append(f'''    <g fill="#B3C2D5" font-size="19">
      <text x="42" y="391">Updated {escape(date)} UTC</text>
      <text x="532" y="391">Bars show share of repositories with a detected language.</text>
    </g>
  </g>
</svg>
''')
    return "\n".join(parts)


def main():
    languages = repositories()
    svg = render(languages, datetime.now(timezone.utc).date().isoformat())
    ET.fromstring(svg)
    temp = OUTPUT.with_suffix(".svg.tmp")
    try:
        temp.write_text(svg, encoding="utf-8", newline="\n")
        temp.replace(OUTPUT)
    finally:
        temp.unlink(missing_ok=True)
    print(len(languages), Counter(languages))


if __name__ == "__main__":
    try:
        main()
    except (OSError, HTTPException, ValueError, KeyError, TypeError, ET.ParseError) as exc:
        sys.exit(f"Could not refresh insights: {exc}")
