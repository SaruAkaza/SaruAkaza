"""Gera os cards fixos do perfil. Uso: python profile/gen_assets.py"""
import random
from html import escape

from theme import (AMBER, BG, BORDER, CODE, COPPER, EMBER, MONO, MUTED, STEEL, TEXT, TRACK,
                   chips, lines, panel, save, text)

GRADIENT = (f'<linearGradient id="hot" x1="0" x2="1"><stop offset="0" stop-color="{TEXT}"/>'
            f'<stop offset=".6" stop-color="{AMBER}"/><stop offset="1" stop-color="{EMBER}"/></linearGradient>')


def header():
    """Chuva de código (Matrix) que vira areia ao chegar às dunas (Duna)."""
    rng = random.Random(21)
    glyphs = "ｱｲｳｴｵｶｷｸｹｺｻｼｽｾﾀﾁﾂﾃﾅﾆﾈﾊﾋﾎﾏﾐﾑﾒﾓﾔﾗﾘﾜ0123456789{}<>/=;$#"
    rain = ""
    for x in range(560, 1200, 19):
        # Dois fluxos por coluna, com a mesma velocidade e meia volta de distância, para não se sobreporem.
        seconds, phase, first = rng.uniform(7, 14), rng.random(), rng.randint(-250, -60)
        for stream in range(2):
            length, start = rng.randint(7, 14), first + stream * 330
            column = "".join(
                f'<tspan x="{x}" dy="18" fill-opacity="{1 if i == length - 1 else .12 + .6 * i / length:.2f}">'
                f'{escape(rng.choice(glyphs))}</tspan>' for i in range(length))
            rain += (f'<text class="f" y="{start}" style="--a:{-290 - start}px;--b:{370 - start}px;'
                     f'animation-duration:{seconds:.1f}s;animation-delay:-{seconds * ((phase + stream / 2) % 1):.2f}s">{column}</text>')
    roles = ["Transformo problemas de operação em ferramentas.",
             "Automação com PowerShell, Python e Node.js.",
             "Software e IA com base em operações de TI."]
    rotating = "".join(text(72, 226, r, 21, "#c9ccd4", extra=f'class="r r{i}"') for i, r in enumerate(roles))
    moons = ('<circle cx="852" cy="158" r="78" fill="url(#moon)"/><circle cx="1064" cy="70" r="24" fill="url(#moon)"/>')
    dunes = ('<path d="M470 360 C620 318 720 246 850 236 C930 262 1040 268 1200 214 V360 Z" fill="url(#d1)"/>'
             '<path d="M850 236 C880 268 850 312 790 360 H1200 V214 C1040 268 930 262 850 236 Z" fill="#4a1d0b" fill-opacity=".62"/>'
             '<path d="M0 360 C260 344 520 338 700 312 C860 290 960 292 1060 318 C1110 330 1160 334 1200 330 V360 Z" fill="url(#d2)"/>'
             '<path d="M700 312 C860 290 960 292 1060 318" fill="none" stroke="#ffc27a" stroke-opacity=".55" stroke-width="1.5"/>')
    traveler = ('<path d="M850 206 C846 206 844 209 845 213 C840 219 839 230 838 239 L862 240 '
                'C861 230 860 219 855 213 C856 209 854 206 850 206 Z" fill="#120a07"/>'
                '<path d="M866 204 V240" stroke="#120a07" stroke-width="1.8"/>')
    body = (f'<defs>{GRADIENT}'
            f'<linearGradient id="sky" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d1110"/>'
            f'<stop offset=".55" stop-color="#101512"/><stop offset="1" stop-color="#32160b"/></linearGradient>'
            f'<linearGradient id="code" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="300">'
            f'<stop offset="0" stop-color="{CODE}"/><stop offset=".42" stop-color="{CODE}"/>'
            f'<stop offset=".72" stop-color="{AMBER}"/><stop offset="1" stop-color="{EMBER}"/></linearGradient>'
            f'<linearGradient id="side" gradientUnits="userSpaceOnUse" x1="550" x2="760" y1="0" y2="0">'
            f'<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>'
            f'<linearGradient id="d1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0702a"/>'
            f'<stop offset="1" stop-color="#7a3113"/></linearGradient>'
            f'<linearGradient id="d2" x1="0" x2="1"><stop offset="0" stop-color="#1d100a"/>'
            f'<stop offset=".6" stop-color="#a8481b"/><stop offset="1" stop-color="#5c2410"/></linearGradient>'
            f'<radialGradient id="moon" cx=".35" cy=".35"><stop offset="0" stop-color="#ffe9c7"/>'
            f'<stop offset="1" stop-color="#c98a52"/></radialGradient>'
            f'<mask id="fall" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="360">'
            f'<g fill="url(#side)" font-family="{MONO}" font-size="16">{rain}</g></mask>'
            f'<clipPath id="c"><rect width="1200" height="360" rx="16"/></clipPath></defs>'
            f'<g clip-path="url(#c)"><rect width="1200" height="360" fill="url(#sky)"/>'
            f'<rect width="1200" height="360" fill="url(#code)" mask="url(#fall)"/>{moons}{dunes}{traveler}</g>'
            + text(72, 102, "OPERAÇÕES DE TI  →  AUTOMAÇÃO  →  SOFTWARE E IA", 15, CODE, 700, MONO)
            + text(68, 178, "Matheus Izaias", 74, "url(#hot)", 800, extra='letter-spacing="-2"') + rotating
            + f'<rect x="72" y="258" width="64" height="4" rx="2" fill="{EMBER}"/>'
            + text(152, 265, "Operações de TI na Capgemini", 15, MUTED))
    css = ("@keyframes fall{from{transform:translateY(var(--a))}to{transform:translateY(var(--b))}}"
           "@keyframes role{0%,30%{opacity:1}33%,97%{opacity:0}100%{opacity:1}}"
           ".f{animation:fall 9s linear infinite}"
           ".r{animation:role 15s infinite both}.r1{animation-delay:-10s}.r2{animation-delay:-5s}"
           "@media (prefers-reduced-motion:reduce){.r1,.r2{opacity:0}}")
    save("header.svg", 1200, 360, "Matheus Izaias: operações de TI, automação, software e IA", body, css)


def title(slug, number, label):
    body = (f'<rect y="6" width="5" height="34" rx="2.5" fill="{EMBER}"/>'
            f'<rect x="16" y=".5" width="863.5" height="45" rx="9" fill="{BG}" stroke="{BORDER}"/>'
            + text(36, 29, number, 14, CODE, 700, MONO) + text(70, 30, label, 19, TEXT, 700))
    save(f"title-{slug}.svg", 880, 46, label, body)


def about():
    steps = [("Operações", "suporte e infraestrutura", STEEL), ("Automação", "PowerShell e Python", AMBER),
             ("Software", "web, APIs e dados", EMBER), ("IA", "agentes e modelos", COPPER)]
    track = f'<path d="M50 216 H676" stroke="{BORDER}" stroke-width="3"/>'
    for i, (name, detail, color) in enumerate(steps):
        x = 40 + i * 212
        track += (f'<circle cx="{x+10}" cy="216" r="9" fill="{BG}" stroke="{color}" stroke-width="4"/>'
                  + text(x, 254, name, 18, TEXT, 700) + text(x, 277, detail, 14, MUTED))
    body = panel(880, 308) + lines(40, 52, [
        "Trabalho com operações de TI na Capgemini e estudo Análise e Desenvolvimento",
        "de Sistemas na Universidade Cruzeiro do Sul.",
        "Conheço o problema pelo lado de quem opera. Por isso construo ferramentas para",
        "monitorar, automatizar e simplificar o trabalho do dia a dia."], 28, size=19) + track
    save("about.svg", 880, 308, "Sobre Matheus Izaias", body)


def project(slug, w, h, kicker, name, rows, tags, color, link="ver código ↗"):
    body = (panel(w, h) + f'<rect x="28" y="1" width="72" height="4" rx="2" fill="{color}"/>'
            + text(28, 42, kicker, 12, color, 700, MONO) + text(28, 80, name, 29, TEXT, 800)
            + lines(28, 114, rows, 24, size=16.5, color=MUTED)
            + chips(28, h - 48, tags, color)[0] + text(w - 28, 42, link, 13, MUTED, anchor="end"))
    save(f"project-{slug}.svg", w, h, f"{name}: {' '.join(rows)}", body)


def building():
    items = [("SmartMarket", "Planeja compras de mercado com agentes de IA e cálculo determinístico.", "TypeScript", AMBER),
             ("Comunhão", "Plataforma devocional para igrejas, com app e painel administrativo.", "React Native", EMBER),
             ("App Maromba", "Diário de academia com fichas, séries e histórico por exercício.", "JavaScript", STEEL)]
    body = panel(880, 252)
    for i, (name, detail, tag, color) in enumerate(items):
        y = 46 + i * 80
        if i:
            body += f'<path d="M28 {y-31} H852" stroke="{BORDER}"/>'
        body += (f'<circle cx="35" cy="{y-6}" r="5" fill="{color}"/>' + text(54, y, name, 20, TEXT, 700)
                 + text(54, y + 25, detail, 16, MUTED) + text(852, y, tag, 13, color, font=MONO, anchor="end"))
    save("building.svg", 880, 252, "Em construção: " + "; ".join(f"{n}, {d}" for n, d, *_ in items), body)


def stack():
    groups = [("Operações", ["Windows", "Active Directory", "ServiceNow", "Jira", "TCP/IP", "DNS", "SNMP"], STEEL),
              ("Automação", ["PowerShell", "Python", "GitHub Actions", "Docker"], AMBER),
              ("Software", ["JavaScript", "TypeScript", "Node.js", "Express", "React", "Next.js", "Prisma", "SQL",
                            "PostgreSQL", "SQLite", "REST APIs"], EMBER),
              ("IA e nuvem", ["IA generativa", "Agentes de IA", "Engenharia de prompt", "Azure"], COPPER)]
    body, y = "", 28
    for name, tags, color in groups:
        block, bottom = chips(190, y, tags, color, 852)
        body += text(28, y + 18, name, 17, TEXT, 700) + block
        y = bottom + 22
    save("stack.svg", 880, y + 6, "Tecnologias: " + "; ".join(f"{n}: {', '.join(t)}" for n, t, _ in groups),
         panel(880, y + 6) + body)


def button():
    save("linkedin.svg", 220, 44, "LinkedIn de Matheus Izaias",
         f'<rect width="220" height="44" rx="9" fill="{EMBER}"/>'
         + text(110, 28, "Falar no LinkedIn", 16, "#1a0d04", 700, anchor="middle"))


if __name__ == "__main__":
    header(); about(); building(); stack(); button()
    for n, (slug, label) in enumerate([("about", "Sobre"), ("projects", "Projetos em destaque"),
                                       ("building", "Em construção"), ("stack", "Tecnologias"),
                                       ("activity", "Atividade"), ("contact", "Contato")], 1):
        title(slug, f"{n:02}", label)
    project("printsentinel", 880, 226, "MONITORAMENTO · INFRAESTRUTURA", "PrintSentinel",
            ["Acompanha impressoras de rede via SNMP: suprimentos, alertas, custos e histórico técnico",
             "em um painel web. Tem coletor para Windows, testes automatizados e vídeo de apresentação."],
            ["Node.js", "SNMP", "SQLite", "C#", "PowerShell"], EMBER)
    project("mana", 880, 226, "APP WEB · EDUCAÇÃO", "Maná",
            ["Conhecer a Bíblia um pouco a cada dia: 51 lições, devocional, uso sem internet e painel",
             "para o líder. Está no ar e atende várias igrejas em um só servidor."],
            ["JavaScript", "Node.js", "PostgreSQL", "Docker", "PWA"], AMBER, "ver projeto ↗")
    project("sorteiae", 430, 250, "WEB · PAGAMENTOS", "Sorteiaê",
            ["Campanhas com reserva atômica de", "números, Pix e cartão, painel", "financeiro e sorteio auditável."],
            ["Next.js", "TypeScript", "Prisma"], AMBER)
    project("promptforge", 430, 250, "IA GENERATIVA", "PromptForge",
            ["Transforma ideias em prompts e põe", "várias IAs para debater até chegar", "a um consenso."],
            ["JavaScript", "APIs de LLM"], COPPER)
