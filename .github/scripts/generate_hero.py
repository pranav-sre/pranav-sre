#!/usr/bin/env python3
"""Generate theme-aware terminal-style profile hero SVGs.

Reverse-engineered from arifhaxn/arifhaxn profile banner:
- terminal window chrome
- VISUAL.MAP portrait panel (uses the GitHub profile image)
- SYSTEM.INFO dotted data lines
- animated gradients, scanlines, rain, reveal and blinking cursor
"""
import base64
import html
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AVATAR = ROOT / "logos" / "profile.png"

THEMES = {
    "dark": dict(
        bg="#070B16", panel="#0A101F", panel2="#0C1426", top="#0B1222",
        cyan="#22D3EE", violet="#A78BFA", violet2="#7C3AED", emerald="#10B981",
        text="#F8FAFC", muted="#94A3B8", dim="#475569", live="#F87171",
        stroke="rgba(34,211,238,0.35)", glow="rgba(34,211,238,0.45)",
        pill="rgba(124,58,237,0.28)", line="rgba(255,255,255,0.09)",
        rain="#22D3EE", avatar_ring="#A78BFA",
    ),
    "light": dict(
        bg="#F8FAFC", panel="#FFFFFF", panel2="#F1F5F9", top="#E2E8F0",
        cyan="#0891B2", violet="#7C3AED", violet2="#6D28D9", emerald="#059669",
        text="#0F172A", muted="#475569", dim="#94A3B8", live="#DC2626",
        stroke="rgba(8,145,178,0.35)", glow="rgba(8,145,178,0.25)",
        pill="rgba(124,58,237,0.12)", line="rgba(15,23,42,0.08)",
        rain="#0891B2", avatar_ring="#7C3AED",
    ),
}

LABELS = [
    ("Subject", "Pranav Tiwari"),
    ("Role", "Cloud & DevOps Engineer-in-training"),
    ("Origin", "Mathura, Uttar Pradesh, India"),
    ("Education", "B.Tech CSE, GLA University (2024-2028)"),
    ("Status", "Building + Learning + Shipping"),
    ("ToolChain", "VS Code, Git, Docker, Linux, AWS CLI"),
    ("Core.Lang", "Python, SQL, Java, JavaScript"),
    ("Core.Cloud", "AWS S3, Glue, Athena, IAM, CloudWatch"),
    ("Core.Infra", "CloudFormation, GitHub Actions, Docker"),
    ("Learning", "Kubernetes, Terraform, Observability"),
]
CONTACTS = [
    ("Grid.Mail", "pranavtiwari0813@gmail.com"),
    ("Grid.LinkedIn", "pranav-tiwari-6209a1374"),
    ("Grid.GitHub", "@pranav-sre"),
    ("Grid.Phone", "+91-88815-50858"),
]


def e(s):
    return html.escape(str(s), quote=True)


def dotted(label, value, total=78):
    n = max(2, total - len(label) - len(value) - 2)
    return f"{label} {'.' * n} {value}"


def build(theme_name):
    t = THEMES[theme_name]
    avatar_b64 = "data:image/png;base64," + base64.b64encode(AVATAR.read_bytes()).decode()
    rnd = random.Random(42)

    out = []
    a = out.append
    a('<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="610" viewBox="0 0 1180 610" '
      'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,\'Liberation Mono\',monospace" '
      'role="img" aria-label="Pranav Tiwari terminal profile">')

    # defs
    a('<defs>')
    a(f'<linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">'
      f'<stop offset="0" stop-color="{t["violet2"]}"><animate attributeName="stop-color" '
      f'values="{t["violet2"]};{t["cyan"]};{t["emerald"]};{t["violet2"]}" dur="10s" repeatCount="indefinite"/></stop>'
      f'<stop offset="1" stop-color="{t["emerald"]}"><animate attributeName="stop-color" '
      f'values="{t["emerald"]};{t["violet2"]};{t["cyan"]};{t["emerald"]}" dur="10s" repeatCount="indefinite"/></stop>'
      '</linearGradient>')
    a(f'<linearGradient id="panelGrad" x1="0" y1="0" x2="0" y2="1">'
      f'<stop offset="0" stop-color="{t["panel"]}"/><stop offset="1" stop-color="{t["panel2"]}"/>'
      '</linearGradient>')
    a('<filter id="glow" x="-60%" y="-60%" width="220%" height="220%">'
      '<feGaussianBlur stdDeviation="5"/></filter>')
    a('<clipPath id="winClip"><rect x="2" y="2" width="1176" height="606" rx="18"/></clipPath>')
    a('<clipPath id="avatarClip"><circle cx="236" cy="310" r="162"/></clipPath>')
    a('</defs>')

    a(f'<rect width="1180" height="610" fill="{t["bg"]}"/>')
    a(f'<rect x="2" y="2" width="1176" height="606" rx="18" fill="url(#panelGrad)" stroke="{t["stroke"]}" stroke-width="2"/>')
    a('<g clip-path="url(#winClip)">')

    # terminal chrome
    a(f'<rect x="2" y="2" width="1176" height="46" fill="{t["top"]}"/>')
    a(f'<line x1="2" y1="48" x2="1178" y2="48" stroke="{t["line"]}"/>')
    for cx, col in ((30, "#ff5f56"), (50, "#ffbd2e"), (70, "#27c93f")):
        a(f'<circle cx="{cx}" cy="25" r="5.5" fill="{col}"><animate attributeName="opacity" '
          'values="1;0.55;1" dur="3s" repeatCount="indefinite"/></circle>')
    a(f'<text x="590" y="29" text-anchor="middle" font-size="12" fill="{t["muted"]}">'
      'pranavtiwari0813@gmail.com - % ./profile.sh --live'
      '<tspan fill="' + t['cyan'] + '">_<animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/></tspan></text>')

    # left visual map panel
    a(f'<text x="38" y="74" font-size="10" letter-spacing="3" fill="{t["dim"]}">VISUAL.MAP</text>')
    a(f'<rect x="36" y="84" width="400" height="492" rx="10" fill="none" stroke="{t["cyan"]}" '
      f'stroke-width="2" opacity="0.5" filter="url(#glow)"/>')
    a(f'<rect x="36" y="84" width="400" height="492" rx="10" fill="{t["panel"]}" stroke="{t["stroke"]}"/>')

    # matrix rain behind portrait
    for i in range(24):
        x = 52 + i * 15
        chars = ''.join(rnd.choice('01<>[]{}$#*') for _ in range(14))
        y0 = 90 + rnd.randint(0, 80)
        dur = rnd.uniform(6, 12)
        a(f'<text x="{x}" y="{y0}" font-size="9" fill="{t["rain"]}" opacity="0.16">'
          f'{e(chars)}<animateTransform attributeName="transform" type="translate" '
          f'values="0 -80; 0 470; 0 -80" dur="{dur:.1f}s" begin="-{rnd.uniform(0,dur):.1f}s" '
          'repeatCount="indefinite"/></text>')

    # portrait with animated float
    a('<g>')
    a('<animateTransform attributeName="transform" type="translate" '
      'values="0 0; 0 -6; 0 0" dur="6s" repeatCount="indefinite" calcMode="spline" '
      'keyTimes="0;0.5;1" keySplines="0.4 0 0.6 1;0.4 0 0.6 1"/>')
    a(f'<circle cx="236" cy="310" r="168" fill="none" stroke="{t["avatar_ring"]}" '
      'stroke-width="2" opacity="0.7"><animate attributeName="r" values="168;174;168" '
      'dur="4s" repeatCount="indefinite"/></circle>')
    a(f'<g clip-path="url(#avatarClip)"><image x="74" y="148" width="324" height="324" '
      f'href="{avatar_b64}" preserveAspectRatio="xMidYMid slice"/></g>')
    a(f'<circle cx="236" cy="310" r="162" fill="none" stroke="{t["cyan"]}" stroke-width="3" opacity="0.8"/>')
    a('</g>')

    # scanline over portrait
    a(f'<g clip-path="url(#avatarClip)"><rect x="70" y="140" width="330" height="6" '
      f'fill="{t["cyan"]}" opacity="0.45">'
      '<animateTransform attributeName="transform" type="translate" values="0 0; 0 340; 0 0" '
      'dur="5s" repeatCount="indefinite"/></rect></g>')

    # animated corner brackets
    for x1, y1, x2, y2 in ((48, 96, 92, 96), (48, 96, 48, 140), (380, 96, 336, 96),
                           (380, 96, 380, 140), (48, 564, 92, 564), (48, 564, 48, 520),
                           (380, 564, 336, 564), (380, 564, 380, 520)):
        a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{t["cyan"]}" '
          'stroke-width="3"><animate attributeName="opacity" values="0.25;1;0.25" dur="3s" '
          'repeatCount="indefinite"/></line>')

    a(f'<text x="236" y="555" text-anchor="middle" font-size="10" fill="{t["muted"]}">'
      'pranav@cloud:~ $ whoami</text>')
    a(f'<text x="236" y="569" text-anchor="middle" font-size="11" font-weight="700" fill="{t["cyan"]}">'
      'builder • learner • shipper'
      '<tspan fill="' + t['violet'] + '">_<animate attributeName="opacity" values="1;0;1" dur="1.2s" repeatCount="indefinite"/></tspan></text>')

    # right system info panel
    a(f'<text x="470" y="106" font-size="13" letter-spacing="2" fill="{t["cyan"]}">SYSTEM.INFO</text>')
    a(f'<text x="1125" y="106" font-size="12" fill="{t["live"]}">● LIVE'
      '<animate attributeName="opacity" values="1;0.25;1" dur="1.6s" repeatCount="indefinite"/></text>')
    a(f'<line x1="456" y1="118" x2="1136" y2="118" stroke="url(#accent)" stroke-width="1.5" opacity="0.8"/>')
    a(f'<text x="479" y="136" font-size="14" font-weight="700" fill="{t["violet"]}">'
      'pranavtiwari0813@gmail.com</text>')

    ys = [162, 185, 208, 231, 254, 277, 308, 331, 354, 377, 400]
    for i, ((label, value), y) in enumerate(zip(LABELS, ys)):
        a(f'<text x="470" y="{y}" font-size="14" fill="{t["text"]}" opacity="1">'
          f'<animate attributeName="opacity" values="0.55;1" dur="0.55s" begin="{0.2+i*0.12:.2f}s" fill="freeze"/>'
          f'{e(dotted(label, value))}</text>')

    a(f'<text x="470" y="431" font-size="14" fill="{t["muted"]}">'
      '- Contact ' + '-' * 68 + '</text>')
    for i, ((label, value), y) in enumerate(zip(CONTACTS, (454, 477, 500, 523))):
        a(f'<text x="470" y="{y}" font-size="14" fill="{t["text"]}" opacity="1">'
          f'<animate attributeName="opacity" values="0.55;1" dur="0.55s" begin="{1.5+i*0.14:.2f}s" fill="freeze"/>'
          f'{e(dotted(label, value))}</text>')

    a(f'<text x="470" y="577" font-size="14" fill="{t["muted"]}">'
      '▸ More about me &amp; projects below in README ↓ '
      '<tspan fill="' + t['cyan'] + '">█<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></tspan></text>')

    a('</g></svg>')
    return "".join(out)


def main():
    for theme in ("dark", "light"):
        svg = build(theme)
        path = ROOT / f"{theme}.svg"
        path.write_text(svg, encoding="utf-8")
        print(f"wrote {path} ({len(svg)//1024}KB)")


if __name__ == "__main__":
    main()
