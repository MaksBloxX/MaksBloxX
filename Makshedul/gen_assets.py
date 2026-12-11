#!/usr/bin/env python3
"""Generate reduan-style SVG assets for the Makshedul profile README.

Run:  python3 gen_assets.py
Out:  ./assets/*.svg
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets")
os.makedirs(OUT, exist_ok=True)

BG = "#0d1117"
PANEL = "#161b22"
BORDER = "#30363d"
TEXT = "#e6edf3"
MUTED = "#8b949e"
ACC1 = "#31A8FF"   # matches the existing typing-SVG accent
ACC2 = "#7C3AED"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "SFMono-Regular, Consolas, 'Liberation Mono', monospace"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def write(name: str, body: str) -> None:
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(body)
    print("wrote", os.path.relpath(path, HERE))


# --------------------------------------------------------------------------
# shared defs
# --------------------------------------------------------------------------
def grad_defs(prefix: str) -> str:
    return f"""  <defs>
    <linearGradient id="{prefix}-acc" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{ACC1}"/>
      <stop offset="1" stop-color="{ACC2}"/>
    </linearGradient>
    <linearGradient id="{prefix}-line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{ACC1}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{ACC2}" stop-opacity="0.95"/>
      <stop offset="1" stop-color="{ACC1}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="{prefix}-glow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{ACC1}" stop-opacity="0.35"/>
      <stop offset="1" stop-color="{ACC1}" stop-opacity="0"/>
    </radialGradient>
  </defs>"""


# --------------------------------------------------------------------------
# header banner  (1000 x 300)
# --------------------------------------------------------------------------
def header() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="300" viewBox="0 0 1000 300" fill="none">
{grad_defs("h")}
  <defs>
    <pattern id="h-grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" stroke="#ffffff" stroke-opacity="0.045" stroke-width="1"/>
    </pattern>
    <clipPath id="h-clip"><rect width="1000" height="300" rx="20"/></clipPath>
  </defs>
  <g clip-path="url(#h-clip)">
    <rect width="1000" height="300" fill="{BG}"/>
    <rect width="1000" height="300" fill="url(#h-grid)"/>
    <circle cx="870" cy="30" r="230" fill="url(#h-glow)">
      <animate attributeName="opacity" values="1;0.55;1" dur="6s" repeatCount="indefinite"/>
    </circle>
    <circle cx="70" cy="300" r="200" fill="url(#h-glow)" opacity="0.7">
      <animate attributeName="opacity" values="0.55;1;0.55" dur="6s" repeatCount="indefinite"/>
    </circle>
    <path d="M660 300 L1000 70 L1000 150 L790 300 Z" fill="url(#h-acc)" fill-opacity="0.10"/>
    <text x="778" y="238" font-family="{MONO}" font-size="150" font-weight="700" fill="#ffffff" fill-opacity="0.05">&lt;/&gt;</text>
    <g font-family="{FONT}">
      <text x="60" y="88" font-size="22" fill="{MUTED}">Hi, I&#8217;m</text>
      <text x="57" y="152" font-size="52" font-weight="700" fill="{TEXT}">Md. Makshedul Islam</text>
      <rect x="60" y="174" width="220" height="6" rx="3" fill="url(#h-acc)">
        <animate attributeName="width" values="220;268;220" dur="4.5s" repeatCount="indefinite"/>
      </rect>
      <text x="60" y="218" font-size="21" fill="#c9d1d9">CSE Undergraduate &#183; Project Builder &#183; IoT &amp; Networking</text>
      <text x="60" y="252" font-size="17" fill="{ACC1}">Cybersecurity &amp; Network Engineering aspirant</text>
    </g>
  </g>
  <rect x="1" y="1" width="998" height="298" rx="19" stroke="{BORDER}" stroke-width="2"/>
</svg>
"""


# --------------------------------------------------------------------------
# section divider  (1000 x 26)
# --------------------------------------------------------------------------
def divider() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="26" viewBox="0 0 1000 26" fill="none">
{grad_defs("d")}
  <line x1="30" y1="13" x2="970" y2="13" stroke="url(#d-line)" stroke-width="2"/>
  <rect x="493" y="6" width="14" height="14" rx="3" transform="rotate(45 500 13)" fill="{ACC1}">
    <animate attributeName="opacity" values="1;0.4;1" dur="3s" repeatCount="indefinite"/>
  </rect>
  <circle cx="440" cy="13" r="3" fill="{ACC2}" opacity="0.8"/>
  <circle cx="560" cy="13" r="3" fill="{ACC2}" opacity="0.8"/>
</svg>
"""


# --------------------------------------------------------------------------
# section banner  (900 x 84)
# --------------------------------------------------------------------------
def banner(name: str, title: str, emoji: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="84" viewBox="0 0 900 84" fill="none">
{grad_defs("b")}
  <defs>
    <clipPath id="b-clip"><rect width="900" height="84" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#b-clip)">
    <rect width="900" height="84" fill="{PANEL}"/>
    <rect width="900" height="84" fill="url(#b-acc)" fill-opacity="0.07"/>
    <circle cx="872" cy="8" r="140" fill="url(#b-glow)"/>
  </g>
  <rect x="0.5" y="0.5" width="899" height="83" rx="15.5" stroke="{BORDER}"/>
  <rect x="20" y="18" width="48" height="48" rx="12" fill="url(#b-acc)"/>
  <text x="44" y="50" font-family="{FONT}" font-size="23" text-anchor="middle">{emoji}</text>
  <text x="86" y="46" font-family="{FONT}" font-size="24" font-weight="700" fill="{TEXT}" letter-spacing="2">{esc(title.upper())}</text>
  <rect x="87" y="58" width="72" height="3" rx="1.5" fill="url(#b-acc)"/>
</svg>
"""


# --------------------------------------------------------------------------
# project card  (480 x 150)
# --------------------------------------------------------------------------
def card(name: str, title: str, line1: str, line2: str, tags: list, emoji: str) -> str:
    chips = []
    x = 18
    for t in tags:
        w = int(len(t) * 6.8) + 22
        chips.append(
            f'<rect x="{x}" y="118" width="{w}" height="20" rx="10" fill="#21262d" stroke="{BORDER}"/>'
        )
        chips.append(
            f'<text x="{x + w // 2}" y="132" font-family="{FONT}" font-size="11" fill="{MUTED}" '
            f'text-anchor="middle">{esc(t)}</text>'
        )
        x += w + 8
    chips_xml = "\n    ".join(chips)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="480" height="150" viewBox="0 0 480 150" fill="none">
{grad_defs("c")}
  <defs>
    <clipPath id="c-clip"><rect width="480" height="150" rx="14"/></clipPath>
  </defs>
  <g clip-path="url(#c-clip)">
    <rect width="480" height="150" fill="{PANEL}"/>
    <rect x="16" y="0" width="448" height="4" rx="2" fill="url(#c-acc)"/>
    <circle cx="470" cy="140" r="90" fill="url(#c-glow)" opacity="0.45"/>
  </g>
  <rect x="0.5" y="0.5" width="479" height="149" rx="13.5" stroke="{BORDER}"/>
  <rect x="18" y="18" width="44" height="44" rx="11" fill="url(#c-acc)"/>
  <text x="40" y="47" font-family="{FONT}" font-size="21" text-anchor="middle">{emoji}</text>
  <text x="74" y="46" font-family="{FONT}" font-size="19" font-weight="700" fill="{TEXT}">{esc(title)}</text>
  <text x="18" y="88" font-family="{FONT}" font-size="13" fill="{MUTED}">{esc(line1)}</text>
  <text x="18" y="106" font-family="{FONT}" font-size="13" fill="{MUTED}">{esc(line2)}</text>
  <g>
    {chips_xml}
  </g>
</svg>
"""


# --------------------------------------------------------------------------
def main() -> None:
    write("header.svg", header())
    write("divider.svg", divider())

    write("banner-about.svg", banner("about", "About Me", "\U0001F4AB"))
    write("banner-projects.svg", banner("projects", "Featured Projects", "\U0001F680"))
    write("banner-stack.svg", banner("stack", "Tech Stack", "\U0001F6E0\uFE0F"))
    write("banner-cp.svg", banner("cp", "Problem Solving", "\U0001F9E0"))
    write("banner-ci.svg", banner("ci", "CI/CD Pipelines", "\u2699\uFE0F"))
    write("banner-stats.svg", banner("stats", "Stats & Activity", "\U0001F4CA"))

    projects = [
        ("card-radar.svg", "Arduino Radar System",
         "Ultrasonic radar scanning with Arduino + servo,",
         "plotted live through a Python visualizer.",
         ["Arduino", "Python", "IoT"], "\U0001F4E1"),
        ("card-vlab.svg", "EBAUB Virtual Lab",
         "Interactive virtual laboratory platform built",
         "for EBAUB CSE students and experiments.",
         ["Web", "Education"], "\U0001F9EA"),
        ("card-cisco.svg", "Cisco Packet Tracer Lab",
         "Networking topologies and guided lab exercises",
         "practised end-to-end in Cisco Packet Tracer.",
         ["Networking", "Cisco"], "\U0001F310"),
        ("card-vault.svg", "Telegram Media Vault",
         "Telegram bot that stores, organises and quickly",
         "retrieves your media files on demand.",
         ["Python", "Telegram", "Bot"], "\U0001F916"),
        ("card-cover.svg", "EBAUB Cover Manager",
         "HTML/JS tool to generate and manage document",
         "covers for reports and lab submissions.",
         ["HTML", "JavaScript"], "\U0001F4C4"),
        ("card-verilog.svg", "Verilog Beginner Lab",
         "Beginner-friendly Verilog HDL exercises with",
         "clean testbenches for digital design practice.",
         ["Verilog", "HDL"], "\U0001F4BB"),
    ]
    for p in projects:
        write(p[0], card(*p))

    print("done ->", OUT)


if __name__ == "__main__":
    main()
