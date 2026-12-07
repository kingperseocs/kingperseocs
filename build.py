"""Generates the animated pixel-art SVGs for the GitHub profile README.

Usage:  python3 build.py        -> writes ./assets/*.svg

Edit the CONTENT section below (songs, stats, texts) and run it again.
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)
ICONS = json.loads((ROOT / "icons.json").read_text())  # simple-icons paths (CC0)

# ============================================================ CONTENT (edit me)
SPOTIFY_URL = "https://open.spotify.com/"  # <- your Spotify profile or playlist
SONGS = [  # <- EXAMPLES: replace with your favourite songs (UPPERCASE looks best)
    ("TRACK ONE", "ARTIST ONE", "3:41"),
    ("TRACK TWO", "ARTIST TWO", "4:05"),
    ("TRACK THREE", "ARTIST THREE", "2:58"),
    ("TRACK FOUR", "ARTIST FOUR", "3:27"),
]
STATS = [  # <- skill bars, 0-20 blocks; adjust to taste
    ("BACKEND", 17),
    ("FRONTEND", 15),
    ("DATABASES", 14),
    ("DEVOPS", 11),
]
INVENTORY = [
    ("LANGUAGES", [("Go", "GO"), ("Typescript", "TYPESCRIPT"), ("Javascript", "JAVASCRIPT"), ("Php", "PHP"), ("Dart", "DART")]),
    ("BACKEND", [("Nestjs", "NESTJS"), ("Nodedotjs", "NODE.JS"), ("Express", "EXPRESS"), ("Laravel", "LARAVEL"), ("Jsonwebtokens", "JWT")]),
    ("FRONTEND", [("Nextdotjs", "NEXT.JS"), ("React", "REACT"), ("Astro", "ASTRO"), ("Tailwindcss", "TAILWIND"), ("Shadcnui", "SHADCN/UI")]),
    ("DATA", [("Postgresql", "POSTGRESQL"), ("Mysql", "MYSQL"), ("Drizzle", "DRIZZLE"), ("Typeorm", "TYPEORM")]),
    ("DEVOPS", [("Docker", "DOCKER"), ("Githubactions", "GH ACTIONS"), ("Vercel", "VERCEL"), ("Googlecloud", "GOOGLE CLOUD"), ("Git", "GIT")]),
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


# ============================================================ LUNA (shih tzu)
LUNA = [
    ".......oooooooooo.......",
    ".....ooWWWWWWWWWWoo.....",
    "....oWWWWWWWWWWWWWWo....",
    "...oWWWWWWWWWWWWWWWWo...",
    "..occWWWWWWWWWWWWWWcco..",
    ".occccWWWWWWWWWWWWcccco.",
    ".occdcWWcWWWWWWcWWcdcco.",
    "occdccWcckWWWWkccWccdcco",
    "occdccWcckkWWkkccWccdcco",
    "occdccWWccWWWWccWWccdcco",
    "occddcWWWWWkkWWWWWcddcco",
    "occddcWWWWkkkkWWWWcddcco",
    "occddcWWWWWkkWWWWWcddcco",
    "occddcgWWWWppWWWWgcddcco",
    "occdddgWWWWppWWWWgdddcco",
    ".occddcgWWWWWWWWWgcddco.",
    "..occcogWWWWWWWWgocccoo.",
    "...ooooWWWWWWWWWWoooo...",
    "......oWWWWWWWWWWo......",
    ".....oWWWWWWWWWWWWo.....",
    ".....oWWgWWWWWWgWWo.....",
    ".....oWWgWWWWWWgWWo.....",
    ".....oWsWWsWWsWWsWo.....",
    ".....oooooooooooooo.....",
]
LUNA_COL = {"o": "#2b3550", "W": "#ffffff", "g": "#dfe6f0", "s": "#b8c2d3",
            "c": "#ecd3a8", "d": "#d4ae7a", "k": "#111111", "p": "#f08aa0"}
TAIL = [(19, 18), (20, 17), (21, 16), (21, 17), (20, 18), (22, 15)]  # wagging tail pixels


def luna(x, y, px=5):
    assert all(len(r) == 24 for r in LUNA), "sprite rows must be 24 wide"
    rects = []
    for r, row in enumerate(LUNA):
        for c, ch in enumerate(row):
            if ch in LUNA_COL:
                rects.append(f'<rect x="{c*px}" y="{r*px}" width="{px}" height="{px}" fill="{LUNA_COL[ch]}"/>')
    tail = "".join(f'<rect x="{c*px}" y="{r*px}" width="{px}" height="{px}" fill="{LUNA_COL["W"] if (c, r) != (22, 15) else LUNA_COL["c"]}"/>' for c, r in TAIL)
    # eyelids: cover upper eye pixels for a quick blink
    lids = "".join(f'<rect x="{c*px}" y="{7*px}" width="{px}" height="{px}" fill="{LUNA_COL["c"]}"/>' for c in (9, 14))
    lids += "".join(f'<rect x="{c*px}" y="{8*px}" width="{px}" height="{px}" fill="{LUNA_COL["k"]}"/>' for c in (9, 10, 13, 14))
    return (f'<g transform="translate({x},{y})"><g class="bob">'
            f'<g class="tail">{tail}</g>{"".join(rects)}<g class="lid">{lids}</g></g></g>')


LUNA_CSS = """
  .bob{animation:bob 1.6s steps(1) infinite}
  @keyframes bob{50%{transform:translateY(-5px)}}
  .tail{animation:tail .5s steps(1) infinite}
  @keyframes tail{50%{transform:translate(5px,-5px)}}
  .lid{opacity:0;animation:lid 4.5s steps(1) infinite}
  @keyframes lid{0%,92%{opacity:0}93%,97%{opacity:1}98%{opacity:0}}"""


# ============================================================ HERO
def hero():
    W, H = 840, 380
    b = []
    # twinkling stars
    stars = [(40, 190), (130, 225), (250, 180), (330, 240), (470, 175), (560, 215), (700, 185),
             (790, 240), (610, 270), (200, 270), (760, 300), (420, 290)]
    for i, (sx, sy) in enumerate(stars):
        b.append(f'<rect class="star" x="{sx}" y="{sy}" width="3" height="3" fill="{SKY}" style="animation-delay:{(i*0.53)%3:.2f}s"/>')
    # ground tiles
    gy = 330
    b.append(f'<rect x="0" y="{gy}" width="{W}" height="{H-gy}" fill="{PANEL}"/>')
    b.append(f'<rect x="0" y="{gy}" width="{W}" height="4" fill="{DEEP}"/>')
    for tx in range(0, W, 24):
        for ty in range(gy + 10, H, 12):
            off = 12 if (ty // 12) % 2 else 0
            b.append(f'<rect x="{tx+off}" y="{ty}" width="2" height="2" fill="{EDGE}"/>')

    # player card
    b.append(f'<g class="in">{panel(20, 18, W-40, 136)}')
    b.append(ptext("PLAYER CARD", 40, 34, 1, BLUE))
    for i in range(3):
        b.append(f'<rect x="{W-66 + i*10}" y="34" width="6" height="6" fill="{BLUE if i < 2 else EDGE}"/>')
    rows = [("NAME", "PERSEO CARDENAS", WHITE), ("CLASS", "BACKEND / FULL STACK DEV", WHITE),
            ("BASE", "LIMA, PERU", WHITE), ("STATUS", "OPEN TO WORK", SKY)]
    for i, (k, v, col) in enumerate(rows):
        ry = 54 + i * 22
        b.append(f'<rect x="36" y="{ry-4}" width="{W-72}" height="20" fill="{EDGE2 if i % 2 == 0 else PANEL}"/>')
        b.append(ptext(k, 46, ry, 2, BLUE))
        b.append(ptext(v, 170, ry, 2, col, cls="blink" if k == "STATUS" else ""))
    # XP bar (right)
    b.append(ptext("XP", 560, 54, 2, BLUE))
    for i in range(10):
        if i < 8:  # 80% XP
            b.append(f'<rect class="xp" x="{590 + i*20}" y="52" width="16" height="16" fill="{BLUE}" style="animation-delay:{0.4 + i*0.12:.2f}s"/>')
        b.append(f'<rect x="{590 + i*20}" y="52" width="16" height="16" fill="none" stroke="{EDGE}"/>')
    b.append(ptext("NEXT: GO + AWS", 590, 78, 1, MUTED))
    b.append(ptext("MAIN: GO · TS", 560, 98, 2, WHITE))
    b.append(ptext("GUILD: GITHUB", 560, 120, 2, WHITE))
    b.append("</g>")

    # Luna
    b.append(luna(48, 205))
    b.append(f'<g class="in" style="animation-delay:.4s">{ptext("LUNA", 108, 342, 2, WHITE, anchor="middle")}'
             f'{ptext("LV 99 COMPANION", 108, 362, 1, SKY, anchor="middle")}</g>')
    # speech bubble
    bub = (f'<g class="woof"><rect x="180" y="180" width="96" height="36" fill="{WHITE}"/>'
           f'<rect x="176" y="184" width="4" height="28" fill="{WHITE}"/><rect x="276" y="184" width="4" height="28" fill="{WHITE}"/>'
           f'<rect x="188" y="216" width="10" height="6" fill="{WHITE}"/><rect x="182" y="222" width="6" height="6" fill="{WHITE}"/>'
           f'{ptext("WOOF!", 228, 191, 2, BG, anchor="middle")}</g>')
    b.append(bub)

    # title banner
    b.append(f'<g class="in" style="animation-delay:.6s">')
    b.append(ptext("PERSEO", 300, 206, 6, WHITE))
    b.append(ptext("CARDENAS", 300, 258, 6, BLUE))
    b.append("</g>")
    b.append(f'<g class="in" style="animation-delay:1s">{ptext("BUILDING APIS & WEB PRODUCTS", 302, 310, 2, SKY)}</g>')
    b.append(f'<g class="blink">{ptext("▶ PRESS START", 818, 310, 1, MUTED, anchor="end")}</g>')

    css = LUNA_CSS + """
  .star{animation:tw 3s steps(1) infinite}
  @keyframes tw{50%{opacity:.15}}
  .xp{opacity:0;animation:in .2s steps(1) forwards}
  .woof{opacity:0;animation:woof 6s steps(1) infinite}
  @keyframes woof{0%,55%{opacity:0}56%,80%{opacity:1}81%{opacity:0}}"""
    body = "\n".join(b)
    write("hero.svg", svg(W, H, "Perseo Cardenas - Backend / Full Stack Developer, with Luna the shih tzu", body, css))


# ============================================================ STATS
def stats():
    W = 840
    H = 40 + len(STATS) * 30 + 22
    b = [panel(4, 4, W-8, H-8)]
    b.append(ptext("STATS", 26, 22, 1, BLUE))
    for i, (name, val) in enumerate(STATS):
        y = 42 + i * 30
        b.append(ptext(name, 30, y + 2, 2, WHITE))
        for j in range(20):
            x = 200 + j * 26
            b.append(f'<rect x="{x}" y="{y}" width="22" height="18" fill="{EDGE2}"/>')
            if j < val:
                col = SKY if j == val - 1 else BLUE
                b.append(f'<rect class="fill" x="{x}" y="{y}" width="22" height="18" fill="{col}" style="animation-delay:{0.2 + i*0.15 + j*0.04:.2f}s"/>')
        b.append(ptext(f"{val*5:>3}", 760, y + 2, 2, SKY))
    css = """
  .fill{opacity:0;animation:in .1s steps(1) forwards}"""
    write("stats.svg", svg(W, H, "Skill stats: backend, frontend, databases, devops", "\n".join(b), css))


# ============================================================ INVENTORY
def inventory():
    W = 840
    slot_w, slot_h, gap = 116, 70, 8
    rows_h = len(INVENTORY) * (slot_h + gap)
    H = 44 + rows_h + 10
    b = [panel(4, 4, W-8, H-8)]
    b.append(ptext("INVENTORY", 26, 22, 1, BLUE))
    b.append(ptext(f"{sum(len(i) for _, i in INVENTORY)} ITEMS", W-26, 22, 1, MUTED, anchor="end"))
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
    write("inventory.svg", svg(W, H, "Tech stack inventory: Go, TypeScript, NestJS, Next.js, PostgreSQL, Docker and more", "\n".join(b), css))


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
    # golazo-api: coins dropping into a wallet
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
    quest("quest-golazo.svg", "GOLAZO-API", "IN PROGRESS",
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
    stats()
    inventory()
    quests()
    music()
    print("ok:", sorted(p.name for p in OUT.iterdir()))
