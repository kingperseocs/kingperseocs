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
INVENTORY = [
    ("LANGUAGES", [("Openjdk", "JAVA"), ("Typescript", "TYPESCRIPT"), ("Go", "GO"), ("Javascript", "JAVASCRIPT"), ("Php", "PHP")]),
    ("BACKEND", [("Springboot", "SPRING BOOT"), ("Nestjs", "NESTJS"), ("Nodedotjs", "NODE.JS"), ("Express", "EXPRESS"), ("Laravel", "LARAVEL")]),
    ("FRONTEND", [("Nextdotjs", "NEXT.JS"), ("React", "REACT"), ("Astro", "ASTRO"), ("Tailwindcss", "TAILWIND"), ("Shadcnui", "SHADCN/UI")]),
    ("DATA", [("Postgresql", "POSTGRESQL"), ("Mysql", "MYSQL"), ("Mongodb", "MONGODB"), ("Redis", "REDIS"), ("Typeorm", "TYPEORM")]),
    ("DEVOPS", [("Docker", "DOCKER"), ("Kubernetes", "KUBERNETES"), ("Githubactions", "GH ACTIONS"), ("Googlecloud", "GOOGLE CLOUD"), ("Git", "GIT")]),
    ("TESTING & AI", [("Junit5", "JUNIT"), ("Jest", "JEST"), ("Claude", "CLAUDE CODE"), ("Cursor", "CURSOR")]),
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


# ============================================================ INVENTORY
def inventory():
    W = 840
    slot_w, slot_h, gap = 116, 70, 8
    rows_h = len(INVENTORY) * (slot_h + gap)
    H = 44 + rows_h + 10
    b = [panel(4, 4, W-8, H-8)]
    b.append(ptext("TECH STACK", 26, 22, 1, BLUE))
    b.append(ptext(f"{sum(len(i) for _, i in INVENTORY)} TOOLS", W-26, 22, 1, MUTED, anchor="end"))
    for r, (group, items) in enumerate(INVENTORY):
        y = 40 + r * (slot_h + gap)
        b.append(f'<g class="in" style="animation-delay:{0.1 + r*0.15:.2f}s">')
        b.append(ptext(group, 26, y + slot_h/2 - 7, 2, BLUE))
        for i, (ic, label) in enumerate(items):
            x = 178 + i * (slot_w + gap)
            b.append(f'<rect x="{x}" y="{y}" width="{slot_w}" height="{slot_h}" fill="{EDGE2}" stroke="{EDGE}" stroke-width="2"/>')
            b.append(f'<rect x="{x+2}" y="{y+2}" width="{slot_w-4}" height="3" fill="{EDGE}"/>')
            b.append(icon(ic, x + slot_w/2 - 14, y + 10, 28, WHITE))
            b.append(ptext(label, x + slot_w/2, y + slot_h - 16, 1, SKY, anchor="middle"))
        b.append("</g>")
    # cursor that hops between slots
    b.append(f'<rect class="cur" x="176" y="38" width="{slot_w+4}" height="{slot_h+4}" fill="none" stroke="{WHITE}" stroke-width="2" stroke-dasharray="8 6"/>')
    hops = [(0, 0), (1, 1), (3, 2), (2, 4), (0, 3)]
    n = len(hops)
    frames = []
    for k, (col, row) in enumerate(hops):
        dx, dy = col * (slot_w + gap), row * (slot_h + gap)
        frames.append(f"{k*100/n:.1f}%{{transform:translate({dx}px,{dy}px)}}")
    css = "\n  .cur{animation:hop 10s steps(1) infinite}\n  @keyframes hop{" + "".join(frames) + "}"
    write("inventory.svg", svg(W, H, "Tech stack: Go, TypeScript, NestJS, Next.js, PostgreSQL, Docker and more", "\n".join(b), css))


# ============================================================ QUESTS
def quest(fname, title, status, lines, loot, anim, css_extra):
    W, H = 840, 224
    b = [panel(4, 4, W-8, H-8)]
    b.append(ptext("MAIN QUEST", 26, 22, 1, BLUE))
    sw = tw(status, 1) + 16
    b.append(f'<g class="blink"><rect x="{W-26-sw}" y="17" width="{sw}" height="15" fill="{BLUE}"/>'
             f'{ptext(status, W-26-sw/2, 21, 1, BG, anchor="middle")}</g>')
    b.append(f'<g class="in">{ptext(title, 26, 44, 4, WHITE)}</g>')
    for i, ln in enumerate(lines):
        b.append(f'<g class="in" style="animation-delay:{0.3 + i*0.2:.1f}s">{ptext(ln, 28, 90 + i*22, 2, SKY)}</g>')
    b.append(ptext("LOOT", 28, 186, 1, MUTED))
    for i, ic in enumerate(loot):
        x = 70 + i * 36
        b.append(f'<rect x="{x}" y="174" width="30" height="30" fill="{EDGE2}" stroke="{EDGE}" stroke-width="2"/>')
        b.append(icon(ic, x + 5, 179, 20, WHITE))
    b.append(f'<rect x="608" y="44" width="2" height="160" fill="{EDGE2}"/>')
    b.append(anim)
    write(fname, svg(W, H, f"Quest: {title}", "\n".join(b), css_extra))


def quests():
    # reyperseobet-backend: coins dropping into a wallet
    wallet = [f'<g transform="translate(650,72)">']
    for i in range(3):
        wallet.append(f'<g class="coin" style="animation-delay:{i*0.9:.1f}s">'
                      f'<rect x="{54 + i*18}" y="0" width="14" height="14" fill="{SKY}"/><rect x="{58 + i*18}" y="4" width="6" height="6" fill="{BLUE}"/></g>')
    wallet.append(f'<rect x="20" y="52" width="140" height="70" fill="{DEEP}"/><rect x="20" y="52" width="140" height="10" fill="{BLUE}"/>'
                  f'<rect x="120" y="76" width="40" height="22" fill="{BLUE}"/><rect x="130" y="83" width="8" height="8" fill="{WHITE}"/>'
                  f'{ptext("PEN", 30, 82, 2, WHITE)}</g>')
    wallet.append(f'<g class="plus">{ptext("+50.00", 730, 180, 2, WHITE, anchor="middle")}</g>')
    css_g = """
  .coin{opacity:0;animation:drop 2.7s steps(6) infinite}
  @keyframes drop{0%{opacity:1;transform:translateY(0)}60%{opacity:1;transform:translateY(48px)}61%,100%{opacity:0;transform:translateY(48px)}}
  .plus{opacity:0;animation:plus 2.7s steps(1) infinite}
  @keyframes plus{0%,55%{opacity:0}56%,95%{opacity:1}96%{opacity:0}}"""
    quest("quest-reyperseobet.svg", "REYPERSEOBET-BACKEND", "IN PROGRESS",
          ["SPORTS BETTING API WRITTEN IN GO.",
           "JWT AUTH, PEN WALLET, IDEMPOTENT DEPOSITS",
           "AND A CONCURRENCY-SAFE LEDGER."],
          ["Go", "Postgresql", "Jsonwebtokens", "Docker", "Githubactions"],
          "".join(wallet), css_g)

    # pos-minimarket: printing receipt
    items = [("RICE 1KG", "9.80"), ("MILK", "4.50"), ("BREAD X6", "1.20")]
    r = [f'<g transform="translate(640,56)">',
         f'<rect x="10" y="0" width="160" height="16" fill="{DEEP}"/><rect x="18" y="5" width="144" height="6" fill="{BG}"/>',
         '<g class="paper">',
         f'<rect x="26" y="10" width="128" height="122" fill="{WHITE}"/>']
    for i, (n, p) in enumerate(items):
        r.append(ptext(n, 34, 24 + i * 16, 1, BG))
        r.append(ptext(p, 146, 24 + i * 16, 1, BG, anchor="end"))
    r.append(f'<rect x="34" y="76" width="112" height="2" fill="{MUTED}"/>')
    r.append(ptext("TOTAL", 34, 86, 1, DEEP))
    r.append(ptext("15.50", 146, 86, 1, DEEP, anchor="end"))
    r.append(ptext("THANK YOU!", 90, 108, 1, MUTED, anchor="middle"))
    for zx in range(26, 154, 8):
        r.append(f'<rect x="{zx}" y="132" width="4" height="4" fill="{WHITE}"/>')
    r.append("</g></g>")
    css_p = """
  .paper{clip-path:inset(0 0 100% 0);animation:print 6s steps(12) infinite}
  @keyframes print{0%{clip-path:inset(0 0 100% 0)}50%,90%{clip-path:inset(0 0 0 0)}100%{clip-path:inset(0 0 100% 0)}}"""
    quest("quest-pos.svg", "POS-MINIMARKET", "LIVE",
          ["POINT OF SALE FOR MINIMARKETS:",
           "SALES, PRODUCTS AND STOCK IN A FAST",
           "WEB APP. PLAYABLE DEMO ON VERCEL."],
          ["Nextdotjs", "Typescript", "Drizzle", "Shadcnui", "Vercel"],
          "".join(r), css_p)


# ============================================================ SOUNDTRACK
def music():
    W = 840
    H = 66 + len(SONGS) * 34 + 16
    n = len(SONGS)
    cyc = n * 3
    b = [panel(4, 4, W-8, H-8)]
    b.append(icon("Spotify", 26, 18, 18, BLUE))
    b.append(ptext("SOUNDTRACK  ·  ON REPEAT WHILE CODING", 52, 24, 1, BLUE))
    b.append(ptext("TRACK", 70, 48, 1, MUTED))
    b.append(ptext("ARTIST", 420, 48, 1, MUTED))
    b.append(ptext("TIME", W-30, 48, 1, MUTED, anchor="end"))
    for i, (t, a, d) in enumerate(SONGS):
        y = 62 + i * 34
        delay = f"animation-delay:{i*3}s"
        b.append(f'<rect class="hl" x="18" y="{y}" width="{W-36}" height="28" fill="{EDGE2}" style="{delay}"/>')
        b.append(ptext(f"{i+1:02d}", 30, y + 8, 2, MUTED))
        b.append(ptext(t, 70, y + 8, 2, WHITE))
        b.append(ptext(a, 420, y + 8, 2, SKY))
        b.append(ptext(d, W-30, y + 8, 2, MUTED, anchor="end"))
        eq = []
        for k in range(4):
            eq.append(f'<rect class="bar" x="{360 + k*8}" y="{y+6}" width="5" height="16" fill="{BLUE}" style="animation-delay:{k*0.13:.2f}s"/>')
        b.append(f'<g class="hl" style="{delay}">{"".join(eq)}</g>')
    css = f"""
  .hl{{opacity:0;animation:hl {cyc}s steps(1) infinite}}
  @keyframes hl{{0%{{opacity:1}}{100/n:.2f}%,100%{{opacity:0}}}}
  .bar{{transform-box:fill-box;transform-origin:bottom;animation:eq .6s steps(3) infinite alternate}}
  @keyframes eq{{from{{transform:scaleY(.25)}}to{{transform:scaleY(1)}}}}"""
    write("music.svg", svg(W, H, "Soundtrack: favourite songs on Spotify", "\n".join(b), css))


if __name__ == "__main__":
    hero()
    inventory()
    quests()
    music()
    print("ok:", sorted(p.name for p in OUT.iterdir()))
