#!/usr/bin/env python3
"""Generate a self-contained animated contribution snake.

No third-party action is required. The snake travels a continuous
boustrophedon path across the contribution grid (down week 1, up week 2,
and so on), so it never jumps diagonally like the previous version.
Each contribution cell fades out as the snake's head passes over it,
giving the classic "snake eating the graph" effect.
"""
import html
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
USER = "pranav-sre"
URL = f"https://github.com/users/{USER}/contributions"

COLS, ROWS = 53, 7
STEP, PAD, CELL = 18, 12, 13
DUR = 28.0          # seconds per full pass
BODY = 140          # snake body length in px
NC = COLS * ROWS    # number of cells along the path
PATH_LEN = (NC - 1) * STEP
LEAD = BODY * DUR / PATH_LEN   # head is this far ahead of the trail start

PALETTES = {
    "dark": dict(
        bg="#0A101F",
        dot=["#1b2336", "#3b4a63", "#7C3AED", "#A78BFA", "#22D3EE"],
        body="#C084FC",
        head="#22D3EE",
        glow="#22D3EE",
        eye="#07101f",
        text="#64748B",
    ),
    "light": dict(
        bg="#FFFFFF",
        dot=["#ebedf0", "#a5b4fc", "#818cf8", "#6366f1", "#0891B2"],
        body="#7C3AED",
        head="#0891B2",
        glow="#7C3AED",
        eye="#ffffff",
        text="#94A3B8",
    ),
}


def fetch_cells():
    """Return {(row, col): level} from the public contribution calendar."""
    req = urllib.request.Request(URL, headers={"User-Agent": "profile-snake"})
    with urllib.request.urlopen(req, timeout=25) as r:
        page = r.read().decode("utf-8", "replace")
    found = re.findall(
        r'data-date="([0-9-]+)" id="contribution-day-component-(\d+)-(\d+)" data-level="([0-4])"',
        page,
    )
    return {(int(row), int(col)): int(level) for _, row, col, level in found}


def cell_order():
    """Cells in path order: down even weeks, up odd weeks."""
    order = []
    for col in range(COLS):
        rows = range(ROWS) if col % 2 == 0 else range(ROWS - 1, -1, -1)
        for row in rows:
            order.append((row, col))
    return order


def build(theme, levels):
    p = PALETTES[theme]
    width = PAD * 2 + COLS * STEP
    height = PAD * 2 + ROWS * STEP + 12

    def cx(col):
        return PAD + col * STEP + CELL / 2

    def cy(row):
        return PAD + row * STEP + CELL / 2

    order = cell_order()
    points = [(cx(col), cy(row)) for row, col in order]
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in points)

    out = []
    a = out.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" '
      f'viewBox="0 0 {width} {height}" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" '
      f'role="img" aria-label="{USER} contribution snake">')
    a('<defs>')
    a('<filter id="glow" x="-80%" y="-80%" width="260%" height="260%">'
      '<feGaussianBlur stdDeviation="6"/></filter>')
    a(f'<path id="snakePath" d="{d}" fill="none"/>')
    a('</defs>')

    a(f'<rect width="{width}" height="{height}" rx="10" fill="{p["bg"]}"/>')

    # contribution cells, dimmed in path order as the snake passes
    for idx, (row, col) in enumerate(order):
        level = levels.get((row, col), 0)
        base = p["dot"][level]
        frac = max(0.0001, min(idx / max(1, NC - 1), 0.9975))
        frac2 = min(frac + 0.003, 0.9995)
        a(f'<rect x="{cx(col) - CELL / 2:.1f}" y="{cy(row) - CELL / 2:.1f}" '
          f'width="{CELL}" height="{CELL}" rx="3" fill="{base}">'
          f'<animate attributeName="opacity" values="1;1;0.14;0.14" '
          f'keyTimes="0;{frac:.4f};{frac2:.4f};1" dur="{DUR}s" '
          f'begin="{-LEAD:.3f}s" repeatCount="indefinite"/></rect>')

    # glow under the body
    a(f'<use href="#snakePath" xlink:href="#snakePath" stroke="{p["glow"]}" stroke-width="22" opacity="0.18" '
      f'stroke-linecap="round" stroke-linejoin="round" filter="url(#glow)" '
      f'stroke-dasharray="{BODY} {PATH_LEN}">'
      f'<animate attributeName="stroke-dashoffset" from="0" to="{-PATH_LEN}" '
      f'dur="{DUR}s" repeatCount="indefinite"/></use>')

    # body
    a(f'<use href="#snakePath" xlink:href="#snakePath" stroke="{p["body"]}" stroke-width="12" opacity="0.95" '
      f'stroke-linecap="round" stroke-linejoin="round" '
      f'stroke-dasharray="{BODY} {PATH_LEN}">'
      f'<animate attributeName="stroke-dashoffset" from="0" to="{-PATH_LEN}" '
      f'dur="{DUR}s" repeatCount="indefinite"/></use>')

    # head with eyes, aligned with the leading end of the body
    a(f'<g><animateMotion dur="{DUR}s" begin="{-LEAD:.3f}s" repeatCount="indefinite" '
      'rotate="auto" calcMode="paced"><mpath href="#snakePath" xlink:href="#snakePath"/></animateMotion>'
      f'<circle r="9.5" fill="{p["head"]}"/>'
      f'<circle cx="3.6" cy="-3.2" r="1.7" fill="{p["eye"]}"/>'
      f'<circle cx="3.6" cy="3.2" r="1.7" fill="{p["eye"]}"/></g>')

    a(f'<text x="{PAD}" y="{height - 3}" font-size="9" fill="{p["text"]}">'
      f'@{USER} · contributions · last 12 months</text>')
    a('</svg>')
    return "".join(out)


def main():
    levels = fetch_cells()
    if len(levels) < NC - 10:
        raise SystemExit(f"error: parsed only {len(levels)} contribution cells")

    out = ROOT / "output"
    out.mkdir(exist_ok=True)
    for theme in ("dark", "light"):
        path = out / f"snake-{theme}.svg"
        path.write_text(build(theme, levels), encoding="utf-8")
        print(f"wrote {path} ({len(levels)} cells)")


if __name__ == "__main__":
    main()
