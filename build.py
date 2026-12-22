"""Generates the animated pixel-art SVGs for the GitHub profile README.

Usage:  python3 build.py        -> writes ./assets/*.svg

Edit the CONTENT section below (songs, texts) and run it again.
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)
ICONS = json.loads((ROOT / "icons.json").read_text())  # simple-icons paths (CC0)

# ============================================================ CONTENT (edit me)
SPOTIFY_URL = "https://open.spotify.com/"  # <- your Spotify profile or playlist
SONGS = [  # (track, artist, time) - UPPERCASE looks best
    ("IN THE END", "LINKIN PARK", "3:36"),
    ("SUMMER DAYS", "MARTIN GARRIX", "2:43"),
]
INVENTORY = [  # (area, rows of chips) - each language sits next to its frameworks
    ("Backend", [
        [("Openjdk", "Java"), ("Springboot", "Spring Boot"), ("Go", "Go"), ("Php", "PHP"), ("Laravel", "Laravel")],
        [("Nodedotjs", "Node.js"), ("Nestjs", "NestJS"), ("Express", "Express")],
    ]),
    ("Frontend", [
        [("Typescript", "TypeScript"), ("Javascript", "JavaScript"), ("React", "React"), ("Nextdotjs", "Next.js")],
        [("Astro", "Astro"), ("Tailwindcss", "Tailwind"), ("Shadcnui", "shadcn/ui")],
    ]),
    ("Database", [
        [("Postgresql", "PostgreSQL"), ("Mysql", "MySQL"), ("Microsoftsqlserver", "SQL Server")],
        [("Mongodb", "MongoDB"), ("Redis", "Redis"), ("Typeorm", "TypeORM")],
    ]),
    ("DevOps", [
        [("Docker", "Docker"), ("Kubernetes", "Kubernetes"), ("Githubactions", "GitHub Actions"), ("Git", "Git")],
        [("Amazonaws", "AWS"), ("Googlecloud", "Google Cloud")],
    ]),
    ("Testing", [[("Junit5", "JUnit"), ("Jest", "Jest")]]),
    ("AI", [[("Claude", "Claude Code"), ("Cursor", "Cursor")]]),
]

# ============================================================ PALETTE
BG = "#06080f"
PANEL = "#0b1222"
EDGE = "#1e3a6e"
EDGE2 = "#132447"
WHITE = "#ffffff"
MUTED = "#8ea3c7"
BLUE = "#4ea1ff"
SKY = "#9fd0ff"
DEEP = "#1f5fd1"

# ============================================================ PIXEL FONT (5x7)
G = {
    "A": [" ### ", "#   #", "#   #", "#####", "#   #", "#   #", "#   #"],
    "B": ["#### ", "#   #", "#   #", "#### ", "#   #", "#   #", "#### "],
    "C": [" ####", "#    ", "#    ", "#    ", "#    ", "#    ", " ####"],
    "D": ["#### ", "#   #", "#   #", "#   #", "#   #", "#   #", "#### "],
    "E": ["#####", "#    ", "#    ", "#### ", "#    ", "#    ", "#####"],
    "F": ["#####", "#    ", "#    ", "#### ", "#    ", "#    ", "#    "],
    "G": [" ####", "#    ", "#    ", "#  ##", "#   #", "#   #", " ####"],
    "H": ["#   #", "#   #", "#   #", "#####", "#   #", "#   #", "#   #"],
    "I": ["#####", "  #  ", "  #  ", "  #  ", "  #  ", "  #  ", "#####"],
    "J": ["  ###", "   # ", "   # ", "   # ", "#  # ", "#  # ", " ##  "],
    "K": ["#   #", "#  # ", "# #  ", "##   ", "# #  ", "#  # ", "#   #"],
    "L": ["#    ", "#    ", "#    ", "#    ", "#    ", "#    ", "#####"],
    "M": ["#   #", "## ##", "# # #", "# # #", "#   #", "#   #", "#   #"],
    "N": ["#   #", "##  #", "# # #", "#  ##", "#   #", "#   #", "#   #"],
    "O": [" ### ", "#   #", "#   #", "#   #", "#   #", "#   #", " ### "],
    "P": ["#### ", "#   #", "#   #", "#### ", "#    ", "#    ", "#    "],
    "Q": [" ### ", "#   #", "#   #", "#   #", "# # #", "#  # ", " ## #"],
    "R": ["#### ", "#   #", "#   #", "#### ", "# #  ", "#  # ", "#   #"],
    "S": [" ####", "#    ", "#    ", " ### ", "    #", "    #", "#### "],
    "T": ["#####", "  #  ", "  #  ", "  #  ", "  #  ", "  #  ", "  #  "],
    "U": ["#   #", "#   #", "#   #", "#   #", "#   #", "#   #", " ### "],
    "V": ["#   #", "#   #", "#   #", "#   #", "#   #", " # # ", "  #  "],
    "W": ["#   #", "#   #", "#   #", "# # #", "# # #", "## ##", "#   #"],
    "X": ["#   #", "#   #", " # # ", "  #  ", " # # ", "#   #", "#   #"],
    "Y": ["#   #", "#   #", " # # ", "  #  ", "  #  ", "  #  ", "  #  "],
    "Z": ["#####", "    #", "   # ", "  #  ", " #   ", "#    ", "#####"],
    "0": [" ### ", "#   #", "#  ##", "# # #", "##  #", "#   #", " ### "],
    "1": ["  #  ", " ##  ", "  #  ", "  #  ", "  #  ", "  #  ", " ### "],
    "2": [" ### ", "#   #", "    #", "   # ", "  #  ", " #   ", "#####"],
    "3": ["#### ", "    #", "    #", " ### ", "    #", "    #", "#### "],
    "4": ["#   #", "#   #", "#   #", "#####", "    #", "    #", "    #"],
    "5": ["#####", "#    ", "#    ", "#### ", "    #", "    #", "#### "],
    "6": [" ### ", "#    ", "#    ", "#### ", "#   #", "#   #", " ### "],
    "7": ["#####", "    #", "   # ", "  #  ", "  #  ", "  #  ", "  #  "],
    "8": [" ### ", "#   #", "#   #", " ### ", "#   #", "#   #", " ### "],
    "9": [" ### ", "#   #", "#   #", " ####", "    #", "    #", " ### "],
    " ": ["     "] * 7,
    ".": ["     "] * 6 + ["  #  "],
    ",": ["     "] * 5 + ["  #  ", " #   "],
    ":": ["     ", "  #  ", "     ", "     ", "     ", "  #  ", "     "],
    "/": ["    #", "    #", "   # ", "  #  ", " #   ", "#    ", "#    "],
    "-": ["     ", "     ", "     ", " ### ", "     ", "     ", "     "],
    "_": ["     "] * 6 + ["#####"],
    "!": ["  #  "] * 5 + ["     ", "  #  "],
    "?": [" ### ", "#   #", "    #", "   # ", "  #  ", "     ", "  #  "],
    "&": [" ##  ", "#  # ", "#  # ", " ##  ", "# # #", "#  # ", " ## #"],
    "+": ["     ", "  #  ", "  #  ", "#####", "  #  ", "  #  ", "     "],
    "=": ["     ", "     ", "#####", "     ", "#####", "     ", "     "],
    ">": ["#    ", " #   ", "  #  ", "   # ", "  #  ", " #   ", "#    "],
    "<": ["    #", "   # ", "  #  ", " #   ", "  #  ", "   # ", "    #"],
    "'": ["  #  ", "  #  "] + ["     "] * 5,
    "(": ["   # ", "  #  ", " #   ", " #   ", " #   ", "  #  ", "   # "],
    ")": [" #   ", "  #  ", "   # ", "   # ", "   # ", "  #  ", " #   "],
    "%": ["##  #", "##  #", "   # ", "  #  ", " #   ", "#  ##", "#  ##"],
    "·": ["     ", "     ", "     ", "  #  ", "     ", "     ", "     "],
    "▶": ["#    ", "##   ", "###  ", "#### ", "###  ", "##   ", "#    "],
    "♥": ["     ", " # # ", "#####", "#####", " ### ", "  #  ", "     "],
}


def tw(s, scale=2, gap=1):
    """Pixel width of a string."""
    return len(s) * (5 + gap) * scale - gap * scale if s else 0


def ptext(s, x, y, scale=2, fill=WHITE, gap=1, anchor="start", cls="", style=""):
    """Render text with the pixel font as a single <path>. (x, y) = top-left."""
    if anchor == "end":
        x -= tw(s, scale, gap)
    elif anchor == "middle":
        x -= tw(s, scale, gap) / 2
    x, y = round(x), round(y)
    d = []
    for i, ch in enumerate(s.upper()):
        glyph = G.get(ch, G["?"])
        ox = x + i * (5 + gap) * scale
        for r, row in enumerate(glyph):
            c = 0
            while c < 5:
                if row[c] == "#":
                    start = c
                    while c < 5 and row[c] == "#":
                        c += 1
                    d.append(f"M{ox + start*scale:g} {y + r*scale:g}h{(c-start)*scale:g}v{scale:g}h{-(c-start)*scale:g}z")
                else:
                    c += 1
    c = f' class="{cls}"' if cls else ""
    st = f' style="{style}"' if style else ""
    return f'<path{c}{st} fill="{fill}" d="{"".join(d)}"/>'


def panel(x, y, w, h, fill=PANEL, edge=EDGE, step=4):
    """Rectangle with stepped (pixel) corners and a double border."""
    s = step
    pts = [(x+s, y), (x+w-s, y), (x+w-s, y+s), (x+w, y+s), (x+w, y+h-s), (x+w-s, y+h-s),
           (x+w-s, y+h), (x+s, y+h), (x+s, y+h-s), (x, y+h-s), (x, y+s), (x+s, y+s)]
    p = " ".join(f"{a:g},{b:g}" for a, b in pts)
    return (f'<polygon points="{p}" fill="{fill}" stroke="{edge}" stroke-width="2"/>'
            f'<rect x="{x+6}" y="{y+6}" width="{w-12}" height="{h-12}" fill="none" stroke="{EDGE2}" stroke-width="1"/>')


def icon(name, x, y, size=24, fill=WHITE):
    return (f'<path transform="translate({x:g},{y:g}) scale({size/24:g})" fill="{fill}" '
            f'd="{ICONS[name]}"/>')


CSS = """
  .in{opacity:0;animation:in .5s steps(4) forwards}
  @keyframes in{to{opacity:1}}
  .blink{animation:blink 1.2s steps(1) infinite}
  @keyframes blink{50%{opacity:0}}
  @media (prefers-reduced-motion: reduce){
    *{animation:none!important}
    .in{opacity:1!important}
  }"""


def svg(w, h, title, body, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">\n'
            f'<title>{title}</title>\n<style>{CSS}{css}</style>\n'
            f'<rect width="{w}" height="{h}" fill="{BG}"/>\n{body}\n</svg>\n')


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")


# ============================================================ HERO
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
LINE = "#2b4f8f"


def glyph(kind, cx, cy):
    """Generic line icons for the hero flow: screen, code, ai (robot), data."""
    st = f'fill="none" stroke="{WHITE}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "screen":
        return (f'<rect x="{cx-15}" y="{cy-12}" width="30" height="20" rx="3" {st}/>'
                f'<path d="M{cx-6},{cy+14} H{cx+6} M{cx},{cy+8} V{cy+14}" {st}/>')
    if kind == "code":
        return (f'<path d="M{cx-8},{cy-9} L{cx-16},{cy} L{cx-8},{cy+9} M{cx+8},{cy-9} L{cx+16},{cy} L{cx+8},{cy+9}" {st}/>'
                f'<path d="M{cx+4},{cy-12} L{cx-4},{cy+12}" fill="none" stroke="{SKY}" stroke-width="2" stroke-linecap="round"/>')
    if kind == "ai":
        return (f'<rect x="{cx-13}" y="{cy-8}" width="26" height="20" rx="5" {st}/>'
                f'<path d="M{cx},{cy-8} V{cy-14}" {st}/><circle cx="{cx}" cy="{cy-16}" r="2.2" fill="{SKY}"/>'
                f'<circle class="eye" cx="{cx-5}" cy="{cy+1}" r="2.4" fill="{SKY}"/><circle class="eye" cx="{cx+5}" cy="{cy+1}" r="2.4" fill="{SKY}"/>'
                f'<path d="M{cx-17},{cy-1} V{cy+5} M{cx+17},{cy-1} V{cy+5}" {st}/>')
    return (f'<ellipse cx="{cx}" cy="{cy-10}" rx="13" ry="5" {st}/>'
            f'<path d="M{cx-13},{cy-10} V{cy+10} A13,5 0 0 0 {cx+13},{cy+10} V{cy-10}" {st}/>'
            f'<path d="M{cx-13},{cy} A13,5 0 0 0 {cx+13},{cy}" {st}/>')


def hero():
    W, H = 840, 260
    b = [f'''<defs>
  <radialGradient id="glow" cx="76%" cy="50%" r="50%">
    <stop offset="0" stop-color="#1f5fd1" stop-opacity=".30"/>
    <stop offset="1" stop-color="{BG}" stop-opacity="0"/>
  </radialGradient>
  <pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">
    <rect width="1.5" height="1.5" fill="#1b2a47"/>
  </pattern>
</defs>
<rect width="{W}" height="{H}" fill="url(#dots)"/>
<rect width="{W}" height="{H}" fill="url(#glow)"/>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{EDGE}"/>''']

    # left: identity
    b.append(f'<g class="up">{ptext("PERSE", 48, 70, 7, WHITE)}'
             f'{ptext("DEV", 48 + tw("PERSE", 7) + 7, 70, 7, BLUE)}</g>')
    b.append(f'<text class="up" style="animation-delay:.25s" x="48" y="158" font-family="{SANS}" font-size="24" font-weight="600" fill="{WHITE}">Full Stack Developer <tspan fill="{BLUE}">+ AI</tspan></text>')
    b.append(f'<text class="up" style="animation-delay:.45s" x="48" y="190" font-family="{SANS}" font-size="14" fill="{MUTED}">Lima, Perú</text>')

    # right: screen -> code -> AI -> data, with packets flowing along the links
    cy, size = 130, 60
    nodes = [(480, "screen"), (572, "code"), (664, "ai"), (756, "data")]
    for i in range(len(nodes) - 1):
        x1, x2 = nodes[i][0] + size/2, nodes[i+1][0] - size/2
        b.append(f'<path id="l{i}" d="M{x1},{cy} L{x2},{cy}" stroke="{LINE}" stroke-width="2" stroke-dasharray="4 5"/>')
        b.append(f'<circle r="4" fill="{SKY}"><animateMotion dur="1.4s" begin="{i*0.5}s" repeatCount="indefinite"><mpath href="#l{i}"/></animateMotion></circle>')
    for i, (cx, kind) in enumerate(nodes):
        b.append(f'<g class="up" style="animation-delay:{.3 + i*.15:.2f}s">'
                 f'<rect x="{cx-size/2}" y="{cy-size/2}" width="{size}" height="{size}" rx="16" fill="#0f1a31" stroke="{LINE}" stroke-width="1.5"/>'
                 f'{glyph(kind, cx, cy)}</g>')

    css = """
  .up{opacity:0;animation:up .7s ease forwards}
  @keyframes up{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
  .eye{animation:eye 4s steps(1) infinite}
  @keyframes eye{0%,90%{opacity:1}91%,95%{opacity:0}96%{opacity:1}}
  @media (prefers-reduced-motion: reduce){*{animation:none!important;opacity:1!important}}"""
    title = "PerseDev - Full Stack Developer + AI"
    write("hero.svg",
          f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{title}">\n'
          f'<title>{title}</title>\n<style>{css}</style>\n'
          f'<rect width="{W}" height="{H}" rx="14" fill="{BG}"/>\n' + "\n".join(b) + "\n</svg>\n")


# ============================================================ SHARED CARD STYLE (matches hero)
CARD_CSS = """
  .up{opacity:0;animation:up .7s ease forwards}
  @keyframes up{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
  @media (prefers-reduced-motion: reduce){*{animation:none!important;opacity:1!important}}"""


def cw(text, size):
    """Rough width of sans text in px."""
    return len(text) * size * 0.6


def card(name, W, H, title, body, css="", glow=("80%", "40%")):
    """Write a rounded dark card with dot grid and soft blue glow, like the hero."""
    gx, gy = glow
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{title}">\n'
           f'<title>{title}</title>\n<style>{CARD_CSS}{css}</style>\n'
           f'''<defs>
  <radialGradient id="glow" cx="{gx}" cy="{gy}" r="55%">
    <stop offset="0" stop-color="#1f5fd1" stop-opacity=".22"/>
    <stop offset="1" stop-color="{BG}" stop-opacity="0"/>
  </radialGradient>
  <pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">
    <rect width="1.5" height="1.5" fill="#1b2a47"/>
  </pattern>
</defs>
<rect width="{W}" height="{H}" rx="14" fill="{BG}"/>
<rect width="{W}" height="{H}" rx="14" fill="url(#dots)"/>
<rect width="{W}" height="{H}" rx="14" fill="url(#glow)"/>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{EDGE}"/>\n'''
           + body + "\n</svg>\n")
    write(name, out)


def label(text, x, y, fill=MUTED, anchor="start"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{SANS}" font-size="11" '
            f'font-weight="600" letter-spacing="1.5" fill="{fill}">{text}</text>')


def chip(ic, text, x, y, h=34, size=13):
    w = cw(text, size) + 46
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="10" fill="#0f1a31" stroke="{LINE}"/>'
            f'{icon(ic, x + 12, y + h/2 - 9, 18, WHITE)}'
            f'<text x="{x+36}" y="{y + h/2 + 4.5}" font-family="{SANS}" font-size="{size}" fill="{WHITE}">{text}</text>'), w


# ============================================================ TECH STACK
def inventory():
    W = 840
    chip_h, row_gap, pad = 34, 8, 14  # pad: space above and below each area's divider
    b = []
    y = 24
    for g, (group, rows) in enumerate(INVENTORY):
        b.append(f'<g class="up" style="animation-delay:{0.1 + g*0.12:.2f}s">')
        if g:
            b.append(f'<path d="M32 {y - pad}.5H{W - 32}" stroke="{EDGE2}"/>')
        b.append(f'<text x="32" y="{y+22}" font-family="{SANS}" font-size="13" font-weight="600" fill="{SKY}">{group}</text>')
        for items in rows:
            x = 160
            for ic, name in items:
                svg_chip, w = chip(ic, name, x, y)
                b.append(svg_chip)
                x += w + 8
            y += chip_h + row_gap
        b.append("</g>")
        y += 2 * pad - row_gap
    H = y - 2 * pad + 24
    card("inventory.svg", W, H, "Tech stack: Java, Spring Boot, TypeScript, NestJS, Next.js, PostgreSQL, Docker and more",
         "\n".join(b), glow=("85%", "20%"))


# ============================================================ PROJECTS (compact, two side by side)
def project(fname, title, status, live, line, tech):
    W, H = 410, 124
    sw = cw(status, 11) + 30
    dot = "#4ade80" if live else SKY
    b = [f'<g class="up">',
         f'<text x="24" y="42" font-family="{SANS}" font-size="19" font-weight="700" fill="{WHITE}">{title}</text>',
         f'<rect x="{W-24-sw:.0f}" y="24" width="{sw:.0f}" height="22" rx="11" fill="#0f2a55" stroke="#1f5fd1"/>',
         f'<circle class="pulse" cx="{W-24-sw+12:.0f}" cy="35" r="3.5" fill="{dot}"/>',
         f'<text x="{W-24-sw+21:.0f}" y="39" font-family="{SANS}" font-size="11" font-weight="600" fill="{WHITE}">{status}</text>',
         f'<text x="24" y="68" font-family="{SANS}" font-size="13" fill="{MUTED}">{line}</text>']
    for i, ic in enumerate(tech):
        x = 24 + i * 34
        b.append(f'<rect x="{x}" y="82" width="28" height="28" rx="8" fill="#0f1a31" stroke="{LINE}"/>'
                 f'{icon(ic, x + 6, 88, 16, WHITE)}')
    b.append("</g>")
    css = """
  .pulse{animation:pulse 2s ease-in-out infinite}
  @keyframes pulse{50%{opacity:.3}}"""
    card(fname, W, H, f"Project: {title}", "\n".join(b), css, glow=("90%", "10%"))


def quests():
    project("quest-reyperseobet.svg", "reyperseobet-backend", "In progress", False,
            "Sports betting API in Go with a safe wallet.",
            ["Go", "Postgresql", "Docker"])
    project("quest-pos.svg", "pos-minimarket", "Live demo", True,
            "Point of sale web app for minimarkets.",
            ["Nextdotjs", "Typescript", "Vercel"])


# ============================================================ SOUNDTRACK
def music():
    W = 840
    n = len(SONGS)
    H = 76 + n * 44 + 16
    b = [icon("Spotify", 32, 21, 18, "#1db954"), label("ON REPEAT WHILE CODING", 58, 35)]
    for i, (t, a, d) in enumerate(SONGS):
        y = 58 + i * 44
        b.append(f'<g class="up" style="animation-delay:{0.1 + i*0.12:.2f}s">'
                 f'<rect x="24" y="{y}" width="{W-48}" height="38" rx="10" fill="#0f1a31" stroke="{LINE}"/>'
                 f'<text x="44" y="{y+24}" font-family="{SANS}" font-size="12" fill="{MUTED}">{i+1:02d}</text>'
                 f'<text x="76" y="{y+24}" font-family="{SANS}" font-size="15" font-weight="600" fill="{WHITE}">{t.title()}</text>'
                 f'<text x="380" y="{y+24}" font-family="{SANS}" font-size="14" fill="{SKY}">{a.title()}</text>'
                 f'<text x="{W-44}" y="{y+24}" text-anchor="end" font-family="{SANS}" font-size="13" fill="{MUTED}">{d}</text>')
        for k in range(4):
            b.append(f'<rect class="bar" x="{W-120 + k*7}" y="{y+11}" width="4" height="16" rx="2" fill="{BLUE}" style="animation-delay:{(k*0.17 + i*0.3):.2f}s"/>')
        b.append("</g>")
    css = """
  .bar{transform-box:fill-box;transform-origin:bottom;animation:eq .8s ease-in-out infinite alternate}
  @keyframes eq{from{transform:scaleY(.25)}to{transform:scaleY(1)}}"""
    card("music.svg", W, H, "Soundtrack: Linkin Park and Martin Garrix", "\n".join(b), css, glow=("15%", "30%"))


if __name__ == "__main__":
    hero()
    inventory()
    quests()
    music()
    print("ok:", sorted(p.name for p in OUT.iterdir()))
