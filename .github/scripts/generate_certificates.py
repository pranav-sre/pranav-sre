#!/usr/bin/env python3
"""Generate theme-aware animated certifications cards for the profile README."""
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
THEMES = {
    "dark": dict(bg="#0A101F", panel="#0C1426", cyan="#22D3EE", violet="#A78BFA",
                 emerald="#10B981", text="#F8FAFC", muted="#94A3B8", dim="#475569",
                 stroke="rgba(34,211,238,0.3)", pill="rgba(124,58,237,0.28)"),
    "light": dict(bg="#FFFFFF", panel="#F8FAFC", cyan="#0891B2", violet="#7C3AED",
                  emerald="#059669", text="#0F172A", muted="#475569", dim="#94A3B8",
                  stroke="rgba(8,145,178,0.3)", pill="rgba(124,58,237,0.12)"),
}
CERTS = [
    ("AWS CERTIFIED AI PRACTITIONER", "Amazon Web Services", "2026"),
    ("AWS ACADEMY GRADUATE — CLOUD FOUNDATIONS", "AWS Academy", "2026"),
    ("MICROSOFT CERTIFIED: AZURE FUNDAMENTALS (AZ-900)", "Microsoft", "2026"),
]


def e(s):
    return html.escape(str(s), quote=True)


def build(theme):
    t = THEMES[theme]
    a = []
    a.append('<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="250" viewBox="0 0 1180 250" '
             'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" role="img" '
             'aria-label="Certifications">')
    a.append(f'<defs><linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">'
             f'<stop offset="0" stop-color="{t["violet"]}"><animate attributeName="stop-color" '
             f'values="{t["violet"]};{t["cyan"]};{t["emerald"]};{t["violet"]}" dur="10s" repeatCount="indefinite"/></stop>'
             f'<stop offset="1" stop-color="{t["emerald"]}"><animate attributeName="stop-color" '
             f'values="{t["emerald"]};{t["violet"]};{t["cyan"]};{t["emerald"]}" dur="10s" repeatCount="indefinite"/></stop>'
             '</linearGradient></defs>')
    a.append(f'<rect width="1180" height="250" rx="14" fill="{t["bg"]}"/>')
    a.append(f'<rect x="2" y="2" width="1176" height="246" rx="12" fill="{t["panel"]}" stroke="{t["stroke"]}"/>')
    a.append(f'<text x="22" y="30" font-size="12" letter-spacing="2" fill="{t["cyan"]}">CERTIFICATIONS.list</text>')
    a.append(f'<text x="210" y="30" font-size="10" fill="{t["dim"]}">./credentials.sh --verified</text>')
    a.append(f'<line x1="20" y1="40" x2="1160" y2="40" stroke="url(#accent)" stroke-width="1.5"/>')

    for i, (name, issuer, year) in enumerate(CERTS):
        y = 54 + i * 58
        delay = 0.2 + i * 0.15
        a.append(f'<g opacity="1"><animate attributeName="opacity" values="0.55;1" dur="0.6s" begin="{delay:.2f}s" fill="freeze"/>')
        a.append(f'<rect x="20" y="{y}" width="1140" height="46" rx="8" fill="{t["pill"]}" '
                 f'stroke="{t["stroke"]}"><animate attributeName="stroke-opacity" values="0.4;1;0.4" '
                 f'dur="5s" begin="{i*0.7:.1f}s" repeatCount="indefinite"/></rect>')
        a.append(f'<circle cx="45" cy="{y+23}" r="8" fill="{t["emerald"]}"><animate attributeName="opacity" '
                 f'values="1;0.3;1" dur="2s" begin="{i*0.4:.1f}s" repeatCount="indefinite"/></circle>')
        a.append(f'<text x="66" y="{y+28}" font-size="13" font-weight="700" fill="{t["text"]}">{e(name)}</text>')
        a.append(f'<text x="900" y="{y+28}" font-size="12" fill="{t["muted"]}">{e(issuer)}</text>')
        a.append(f'<text x="1125" y="{y+28}" text-anchor="end" font-size="12" fill="{t["cyan"]}">{year}</text>')
        a.append('</g>')
    a.append(f'<text x="20" y="235" font-size="10" fill="{t["muted"]}">▸ 2 AWS + 1 Azure '
             '<tspan fill="' + t['cyan'] + '">█<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></tspan></text>')
    a.append('</svg>')
    return "".join(a)


def main():
    for theme in ("dark", "light"):
        p = ROOT / f"certifications-{theme}.svg"
        p.write_text(build(theme), encoding="utf-8")
        print(f"wrote {p}")


if __name__ == "__main__":
    main()
