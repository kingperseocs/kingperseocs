"""Genera las SVG animadas del perfil (tema oscuro y claro).

Uso: python3 build.py   -> escribe en ./assets/
"""
from pathlib import Path

OUT = Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)

THEMES = {
    "dark": dict(bg="#0d1117", panel="#161b22", border="#30363d", text="#e6edf3",
                 muted="#8b949e", faint="#21262d", accent="#3fb950",
                 accent2="#2ea043", cell=("#0e4429", "#006d32", "#26a641", "#39d353")),
    "light": dict(bg="#ffffff", panel="#f6f8fa", border="#d0d7de", text="#1f2328",
                  muted="#59636e", faint="#eaeef2", accent="#1a7f37",
                  accent2="#2da44e", cell=("#9be9a8", "#40c463", "#30a14e", "#216e39")),
}

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"


def base_css(t):
    return f"""
  .sans{{font-family:{SANS}}}
  .mono{{font-family:{MONO}}}
  .fade{{opacity:0;animation:fade .7s ease forwards}}
  @keyframes fade{{from{{opacity:0;transform:translateY(4px)}}to{{opacity:1;transform:none}}}}
  .blink{{animation:blink 1.1s steps(1) infinite}}
  @keyframes blink{{50%{{opacity:0}}}}
  @media (prefers-reduced-motion: reduce){{
    *{{animation:none!important;opacity:1!important}}
  }}"""


def wipe(id_, x, y, w, h, begin, dur):
    """clipPath que revela de izquierda a derecha (efecto de tipeo suave)."""
    return (f'<clipPath id="{id_}"><rect x="{x}" y="{y}" width="0" height="{h}">'
            f'<animate attributeName="width" from="0" to="{w}" begin="{begin}s" '
            f'dur="{dur}s" fill="freeze" calcMode="linear"/></rect></clipPath>')


# ---------------------------------------------------------------- HERO
def hero(name, t):
    W, H = 840, 300
    c = t["cell"]
    # cuadrícula tipo contribuciones (derecha)
    cols, rows, size, gap = 12, 7, 13, 4
    gx, gy = 600, 72
    # patrón determinista de celdas "encendidas"
    lit = {(1, 2): 1, (2, 2): 2, (2, 3): 3, (3, 1): 1, (4, 4): 2, (5, 3): 3,
           (5, 4): 1, (6, 2): 2, (7, 5): 3, (8, 1): 1, (8, 3): 2, (9, 4): 3,
           (10, 2): 1, (10, 5): 2, (11, 3): 3, (3, 5): 2, (0, 4): 1, (6, 6): 1,
           (9, 0): 2, (11, 1): 1}
    cells = []
    for i in range(cols):
        for j in range(rows):
            x, y = gx + i * (size + gap), gy + j * (size + gap)
            cells.append(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="3" fill="{t["faint"]}"/>')
            if (i, j) in lit:
                lvl = lit[(i, j)]
                delay = round((i * 0.37 + j * 0.23) % 6, 2)
                cells.append(
                    f'<rect class="cell" x="{x}" y="{y}" width="{size}" height="{size}" rx="3" '
                    f'fill="{c[lvl]}" style="animation-delay:{delay}s"/>')
    grid = "\n    ".join(cells)
    gw = cols * (size + gap) - gap
    gh = rows * (size + gap) - gap

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Perseo Cárdenas — Software Developer">
  <title>Perseo Cárdenas — Software Developer</title>
  <style>{base_css(t)}
  .cell{{opacity:.15;animation:glow 6s ease-in-out infinite}}
  @keyframes glow{{0%,100%{{opacity:.15}}45%,60%{{opacity:1}}}}
  .dot{{animation:pulse 2.4s ease-in-out infinite}}
  @keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
  </style>
  <defs>
    {wipe("w1", 32, 52, 260, 24, 0.3, 0.9)}
  </defs>

  <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>
  <!-- barra de ventana -->
  <g class="fade" style="animation-delay:0s">
    <circle cx="24" cy="22" r="5" fill="{t["border"]}"/>
    <circle cx="40" cy="22" r="5" fill="{t["border"]}"/>
    <circle cx="56" cy="22" r="5" fill="{t["border"]}"/>
    <text x="{W/2}" y="26" text-anchor="middle" class="mono" font-size="11" fill="{t["muted"]}">~/kingperseocs — zsh</text>
  </g>
  <line x1="0" y1="40" x2="{W}" y2="40" stroke="{t["border"]}"/>

  <!-- prompt -->
  <g clip-path="url(#w1)">
    <text x="32" y="70" class="mono" font-size="13" fill="{t["accent"]}">perseo@lima<tspan fill="{t["muted"]}">:</tspan><tspan fill="{t["text"]}">~$</tspan> <tspan fill="{t["text"]}">whoami</tspan></text>
  </g>

  <text x="30" y="122" class="sans fade" font-size="42" font-weight="700" fill="{t["text"]}" letter-spacing="-0.5" style="animation-delay:1.3s">Perseo Cárdenas</text>
  <text x="32" y="152" class="sans fade" font-size="17" font-weight="600" fill="{t["accent"]}" style="animation-delay:1.6s">Software Developer <tspan fill="{t["muted"]}" font-weight="400">/</tspan> Backend <tspan fill="{t["muted"]}" font-weight="400">/</tspan> Full Stack</text>
  <text x="32" y="180" class="sans fade" font-size="13.5" fill="{t["muted"]}" style="animation-delay:1.9s">Construyo APIs sólidas y productos web de punta a punta.</text>

  <g class="fade" style="animation-delay:2.2s">
    <text x="32" y="220" class="mono" font-size="12" fill="{t["text"]}">go <tspan fill="{t["muted"]}">·</tspan> typescript <tspan fill="{t["muted"]}">·</tspan> nestjs <tspan fill="{t["muted"]}">·</tspan> next.js <tspan fill="{t["muted"]}">·</tspan> postgresql <tspan fill="{t["muted"]}">·</tspan> docker</text>
  </g>

  <g class="fade" style="animation-delay:2.5s">
    <circle class="dot" cx="37" cy="255" r="4" fill="{t["accent"]}"/>
    <text x="48" y="259" class="mono" font-size="11.5" fill="{t["muted"]}">Lima, Perú · UTC-5 · abierto a nuevas oportunidades</text>
    <text x="404" y="259" class="mono blink" font-size="13" fill="{t["accent"]}">▍</text>
  </g>

  <!-- cuadrícula -->
  <g class="fade" style="animation-delay:.6s">
    <text x="{gx}" y="{gy-14}" class="mono" font-size="10.5" fill="{t["muted"]}">// commits &gt; palabras</text>
    {grid}
    <text x="{gx+gw}" y="{gy+gh+22}" text-anchor="end" class="mono" font-size="10" fill="{t["muted"]}">menos <tspan fill="{c[0]}">■</tspan> <tspan fill="{c[1]}">■</tspan> <tspan fill="{c[2]}">■</tspan> <tspan fill="{c[3]}">■</tspan> más</text>
  </g>
</svg>'''
    (OUT / f"hero-{name}.svg").write_text(svg, encoding="utf-8")


# ---------------------------------------------------------------- STACK
STACK = [
    ("lenguajes", ["Go", "TypeScript", "JavaScript", "PHP", "Dart"]),
    ("backend", ["NestJS", "Node.js", "Express", "Laravel", "JWT"]),
    ("frontend", ["Next.js", "React", "Astro", "Tailwind CSS", "shadcn/ui"]),
    ("datos", ["PostgreSQL", "MySQL", "Drizzle ORM", "TypeORM"]),
    ("devops", ["Docker", "GitHub Actions", "Vercel", "Google Cloud", "Git"]),
]


def stack(name, t):
    W = 840
    rowh, top = 44, 26
    H = top + rowh * len(STACK) + 12
    char = 7.6  # ancho aprox. de carácter mono a 12px
    out = []
    for r, (label, items) in enumerate(STACK):
        y = top + r * rowh
        d = 0.15 + r * 0.18
        out.append(f'<g class="fade" style="animation-delay:{d:.2f}s">')
        out.append(f'<text x="24" y="{y+19}" class="mono" font-size="12" fill="{t["muted"]}">{label}</text>')
        out.append(f'<line x1="120" y1="{y+15}" x2="134" y2="{y+15}" stroke="{t["border"]}"/>')
        x = 146
        for it in items:
            w = len(it) * char + 24
            out.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="28" rx="14" fill="{t["panel"]}" stroke="{t["border"]}"/>')
            out.append(f'<circle cx="{x+13}" cy="{y+14}" r="3" fill="{t["accent"]}"/>')
            out.append(f'<text x="{x+22}" y="{y+18.5}" class="mono" font-size="12" fill="{t["text"]}">{it}</text>')
            x += w + 10
        out.append("</g>")
    body = "\n  ".join(out)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Stack tecnológico">
  <title>Stack: Go, TypeScript, NestJS, Next.js, React, PostgreSQL, Docker y más</title>
  <style>{base_css(t)}</style>
  {body}
</svg>'''
    (OUT / f"stack-{name}.svg").write_text(svg, encoding="utf-8")


# ---------------------------------------------------------------- PROYECTOS
def card_shell(t, title, lang, lang_color, desc_lines, chips, inner, extra_css=""):
    W, H = 410, 250
    desc = "".join(
        f'<text x="22" y="{74 + i*18}" class="sans" font-size="12.5" fill="{t["muted"]}">{l}</text>'
        for i, l in enumerate(desc_lines))
    cx, chip_svg = 22, []
    for ch in chips:
        w = len(ch) * 7.0 + 18
        chip_svg.append(f'<rect x="{cx}" y="214" width="{w:.0f}" height="20" rx="10" fill="none" stroke="{t["border"]}"/>'
                        f'<text x="{cx + w/2:.1f}" y="227.5" text-anchor="middle" class="mono" font-size="11" fill="{t["muted"]}">{ch}</text>')
        cx += w + 6
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{title}">
  <title>{title}</title>
  <style>{base_css(t)}{extra_css}</style>
  <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>
  <g class="fade">
    <path transform="translate(22,26)" fill="{t["muted"]}" d="M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.25.25 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z"/>
    <text x="46" y="39" class="sans" font-size="17" font-weight="600" fill="{t["text"]}">{title}</text>
    <circle cx="{W-22-len(lang)*6.3-10:.0f}" cy="34" r="5" fill="{lang_color}"/>
    <text x="{W-22}" y="38" text-anchor="end" class="sans" font-size="12" fill="{t["muted"]}">{lang}</text>
    {desc}
  </g>
  <g class="fade" style="animation-delay:.3s">{inner}</g>
  <g class="fade" style="animation-delay:.5s">{"".join(chip_svg)}</g>
</svg>'''


def golazo(name, t):
    # mini ledger: filas que aparecen en bucle de 9s
    rows = [
        ("POST /wallets/me/deposits", "201", t["accent"]),
        ("Idempotency-Key: 7f3a…e1", "ok", t["accent"]),
        ("ledger.sum == wallet.balance", "✓", t["accent"]),
    ]
    inner = [f'<rect x="22" y="112" width="366" height="88" rx="8" fill="{t["panel"]}" stroke="{t["border"]}"/>']
    for i, (l, r, col) in enumerate(rows):
        y = 136 + i * 24
        inner.append(
            f'<g class="row" style="animation-delay:{0.8 + i*0.8:.1f}s">'
            f'<text x="36" y="{y}" class="mono" font-size="11.5" fill="{t["muted"]}"><tspan fill="{t["accent"]}">›</tspan> {l}</text>'
            f'<text x="374" y="{y}" text-anchor="end" class="mono" font-size="11.5" fill="{col}">{r}</text></g>')
    css = """
  .row{opacity:0;animation:row 9s ease infinite}
  @keyframes row{0%{opacity:0}6%,85%{opacity:1}95%,100%{opacity:0}}"""
    svg = card_shell(
        t, "golazo-api", "Go", "#00ADD8",
        ["API de apuestas deportivas: usuarios con JWT, billetera en",
         "soles, depósitos idempotentes y seguros ante concurrencia."],
        ["Go", "PostgreSQL", "JWT", "Docker", "CI"],
        "".join(inner), css)
    (OUT / f"project-golazo-{name}.svg").write_text(svg, encoding="utf-8")


def pos(name, t):
    items = [("Arroz 1kg", "x2", "9.80"), ("Leche entera", "x1", "4.50"), ("Pan francés", "x6", "1.20")]
    inner = [f'<rect x="22" y="112" width="366" height="88" rx="8" fill="{t["panel"]}" stroke="{t["border"]}"/>']
    for i, (n, q, p) in enumerate(items):
        y = 132 + i * 18
        inner.append(
            f'<g class="row" style="animation-delay:{0.8 + i*0.6:.1f}s">'
            f'<text x="36" y="{y}" class="mono" font-size="11.5" fill="{t["text"]}">{n}</text>'
            f'<text x="250" y="{y}" class="mono" font-size="11.5" fill="{t["muted"]}">{q}</text>'
            f'<text x="374" y="{y}" text-anchor="end" class="mono" font-size="11.5" fill="{t["text"]}">S/ {p}</text></g>')
    inner.append(
        f'<g class="row" style="animation-delay:2.8s">'
        f'<line x1="36" y1="178" x2="374" y2="178" stroke="{t["border"]}" stroke-dasharray="3 3"/>'
        f'<text x="36" y="193" class="mono" font-size="11.5" font-weight="700" fill="{t["accent"]}">TOTAL</text>'
        f'<text x="374" y="193" text-anchor="end" class="mono" font-size="11.5" font-weight="700" fill="{t["accent"]}">S/ 15.50</text></g>')
    css = """
  .row{opacity:0;animation:row 9s ease infinite}
  @keyframes row{0%{opacity:0}6%,85%{opacity:1}95%,100%{opacity:0}}"""
    svg = card_shell(
        t, "pos-minimarket", "TypeScript", "#3178C6",
        ["Punto de venta para minimarkets: ventas, productos e",
         "inventario en una app web rápida. Demo en Vercel."],
        ["Next.js", "TypeScript", "Drizzle", "shadcn/ui"],
        "".join(inner), css)
    (OUT / f"project-pos-{name}.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    for n, t in THEMES.items():
        hero(n, t)
        stack(n, t)
        golazo(n, t)
        pos(n, t)
    print("ok:", sorted(p.name for p in OUT.iterdir()))
