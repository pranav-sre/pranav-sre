#!/usr/bin/env python3
"""Generate animated contribution snake previews from public GitHub contribution data.

The Platane workflow in .github/workflows/snake.yml regenerates the canonical
snake SVGs after push. This script creates committed placeholder SVGs so the
README is not broken before the first workflow run.
"""
import html
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
USER = "pranav-sre"
URL = f"https://github.com/users/{USER}/contributions"

PALETTES = {
    "dark": dict(bg="#0A101F", dot=["#2d3343", "#4b5563", "#7C3AED", "#A78BFA", "#22D3EE"],
                 snake="#C084FC", glow="#22D3EE", text="#94A3B8"),
    "light": dict(bg="#FFFFFF", dot=["#ebedf0", "#a5b4fc", "#818cf8", "#6366f1", "#0891B2"],
                  snake="#0891B2", glow="#7C3AED", text="#475569"),
}


def fetch_cells():
    req = urllib.request.Request(URL, headers={"User-Agent": "profile-snake-preview"})
    with urllib.request.urlopen(req, timeout=20) as r:
        page = r.read().decode("utf-8", "replace")
    found = re.findall(r'data-date="([0-9-]+)" id="contribution-day-component-(\d+)-(\d+)" data-level="([0-4])"', page)
    return [(date, int(row), int(col), int(level)) for date, row, col, level in found]


def build(theme, cells):
    p = PALETTES[theme]
    step, pad = 21, 12
    width = pad * 2 + 53 * step
    height = pad * 2 + 7 * step + 8
    x = lambda col: pad + col * step
    y = lambda row: pad + row * step

    ordered = sorted(cells, key=lambda c: c[0])
    pts = [(x(col) + step // 2, y(row) + step // 2) for _, row, col, _ in ordered]
    d = "M " + " L ".join(f"{px} {py}" for px, py in pts)

    a = []
    a.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
             f'viewBox="0 0 {width} {height}" font-family="ui-monospace,monospace" '
             f'role="img" aria-label="{USER} contribution snake">')
    a.append(f'<rect width="{width}" height="{height}" rx="10" fill="{p["bg"]}"/>')
    a.append(f'<defs><filter id="blur"><feGaussianBlur stdDeviation="4"/></filter>')
    a.append(f'<path id="snakePath" d="{d}" fill="none"/></defs>')
    a.append(f'<text x="{pad}" y="{height-2}" font-size="8" fill="{p["text"]}">{USER} contribution trail • generated preview</text>')

    for _, row, col, level in cells:
        fill = p["dot"][level]
        a.append(f'<rect x="{x(col)}" y="{y(row)}" width="13" height="13" rx="3" fill="{fill}">'
                 f'<animate attributeName="opacity" values="0.72;1;0.72" dur="{3+level:.1f}s" '
                 f'begin="-{(col % 11) * 0.2:.1f}s" repeatCount="indefinite"/></rect>')

    a.append(f'<use href="#snakePath" stroke="{p["glow"]}" stroke-width="12" opacity="0.16" filter="url(#blur)"/>')
    a.append(f'<use href="#snakePath" stroke="{p["snake"]}" stroke-width="5" stroke-linecap="round" '
             'stroke-linejoin="round" fill="none" stroke-dasharray="120 1800">'
             '<animate attributeName="stroke-dashoffset" from="1900" to="0" dur="26s" repeatCount="indefinite"/></use>')
    a.append(f'<circle r="7" fill="{p["snake"]}" stroke="{p["bg"]}" stroke-width="2">'
             '<animateMotion dur="26s" repeatCount="indefinite" rotate="auto"><mpath href="#snakePath"/></animateMotion>'
             '<animate attributeName="r" values="6;8;6" dur="1.2s" repeatCount="indefinite"/></circle>')
    a.append('</svg>')
    return "".join(a)


def main():
    cells = fetch_cells()
    out = ROOT / "output"
    out.mkdir(exist_ok=True)
    for theme in ("dark", "light"):
        path = out / f"snake-{theme}.svg"
        path.write_text(build(theme, cells), encoding="utf-8")
        print(f"wrote {path} ({len(cells)} days)")


if __name__ == "__main__":
    main()
