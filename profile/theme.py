"""Paleta e peças comuns dos cards do perfil."""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent
BG, BORDER, TRACK = "#15171c", "#2f323b", "#23262e"
TEXT, MUTED = "#f4f1ea", "#a3a7b3"
EMBER, AMBER, STEEL, COPPER = "#f97316", "#fbbf24", "#93b4d0", "#e2856e"
CODE = "#4ade80"
SANS = "'Segoe UI',Inter,Roboto,'Helvetica Neue',Arial,sans-serif"
MONO = "'Cascadia Code','JetBrains Mono',Consolas,Menlo,monospace"


def text(x, y, value, size=16, color=TEXT, weight=400, font=SANS, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{color}" text-anchor="{anchor}" {extra}>{escape(str(value))}</text>')


def lines(x, y, rows, step=24, **kw):
    return "".join(text(x, y + i * step, row, **kw) for i, row in enumerate(rows))


def chips(x, y, names, color=AMBER, limit=None):
    """Etiquetas em linha, quebrando quando passam de `limit`."""
    out, cx, cy = [], x, y
    for name in names:
        w = round(len(name) * 7.3 + 22)
        if limit and cx + w > limit:
            cx, cy = x, cy + 34
        out.append(f'<rect x="{cx}" y="{cy}" width="{w}" height="26" rx="6" fill="{TRACK}" stroke="{BORDER}"/>'
                   + text(cx + w / 2, cy + 17.5, name, 12, color, font=MONO, anchor="middle"))
        cx += w + 8
    return "".join(out), cy + 26


def panel(w, h):
    return f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>'


def save(name, w, h, title, body, css=""):
    motion = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
           f'<title>{escape(title)}</title><style>{css}{motion}</style>{body}</svg>\n')
    target = OUT / name
    temporary = target.with_suffix(".tmp")
    temporary.write_text(svg, encoding="utf-8", newline="\n")
    temporary.replace(target)
