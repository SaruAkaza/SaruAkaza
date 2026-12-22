"""Gera o card de atividade com dados públicos do GitHub. Requer GITHUB_TOKEN."""
import json
import os
import urllib.request
from collections import defaultdict
from datetime import date

from theme import (AMBER, BORDER, COPPER, EMBER, MONO, MUTED, STEEL, TEXT, TRACK, panel, save, text)

LOGIN = "SaruAkaza"
IGNORED = {"SaruAkaza", "skills-introduction-to-git"}
QUERY = """query($login:String!){user(login:$login){
 contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount weekday}}}}
 repositories(first:100,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER){nodes{name isArchived
  languages(first:20){edges{size node{name}}}}}}}"""
HEAT = [TRACK, "#6b3416", "#b4501a", EMBER, AMBER]
MONTHS = "jan fev mar abr mai jun jul ago set out nov dez".split()


def fetch(token):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        {"Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-stats"})
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    user = (payload.get("data") or {}).get("user")
    if payload.get("errors") or not user:
        raise RuntimeError(f"Resposta inesperada do GitHub: {payload.get('errors')}")
    return user


def language_share(repos):
    """Média das proporções por projeto, para um repositório grande não dominar o resultado."""
    totals, counted = defaultdict(float), 0
    for repo in repos:
        edges = repo["languages"]["edges"]
        size = sum(e["size"] for e in edges)
        if repo["name"] in IGNORED or not size:
            continue
        counted += 1
        for e in edges:
            totals[e["node"]["name"]] += e["size"] / size
    return sorted(((n, v / counted) for n, v in totals.items()), key=lambda i: -i[1]) if counted else []


def level(count):
    return 0 if count == 0 else 1 if count < 3 else 2 if count < 6 else 3 if count < 10 else 4


def render(user):
    calendar = user["contributionsCollection"]["contributionCalendar"]
    weeks = calendar["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    active = sum(d["contributionCount"] > 0 for d in days)
    projects = sum(r["name"] not in IGNORED and not r["isArchived"] for r in user["repositories"]["nodes"])
    body = panel(880, 390)
    for i, (value, label, color) in enumerate([(calendar["totalContributions"], "contribuições em 12 meses", EMBER),
                                                (active, "dias com atividade", AMBER),
                                                (projects, "projetos públicos", STEEL)]):
        x = 28 + i * 282
        body += text(x, 66, value, 42, color, 800) + text(x, 92, label, 15, MUTED)
    body += f'<path d="M28 116 H852" stroke="{BORDER}"/>'
    seen = None
    for i, week in enumerate(weeks):
        x = 28 + i * 15.55
        month = date.fromisoformat(week["contributionDays"][0]["date"]).month
        if month != seen and i < len(weeks) - 2:
            if seen is not None or date.fromisoformat(week["contributionDays"][0]["date"]).day < 15:
                body += text(round(x, 1), 142, MONTHS[month - 1], 12, MUTED, font=MONO)
            seen = month
        for d in week["contributionDays"]:
            body += (f'<rect x="{x:.1f}" y="{152 + d["weekday"] * 15.5}" width="12.5" height="12.5" rx="3" '
                     f'fill="{HEAT[level(d["contributionCount"])]}"/>')
    ranked = language_share(user["repositories"]["nodes"])
    top = ranked[:4]
    if ranked[4:]:
        top.append(("Outras", sum(v for _, v in ranked[4:])))
    body += text(28, 296, "Linguagens, média entre os projetos públicos", 14, MUTED)
    x, bar, legend = 28.0, "", ""
    for i, ((name, share), color) in enumerate(zip(top, [EMBER, STEEL, AMBER, COPPER, "#6d7280"])):
        width = share * 824
        bar += f'<rect x="{x:.1f}" y="310" width="{width:.1f}" height="12" fill="{color}"/>'
        x += width
        lx = 28 + i * 166
        legend += (f'<circle cx="{lx+5}" cy="351" r="5" fill="{color}"/>' + text(lx + 17, 356, name, 14, TEXT, 600)
                   + text(lx + 17, 374, f"{share:.0%}", 13, MUTED, font=MONO))
    body += f'<clipPath id="b"><rect x="28" y="310" width="824" height="12" rx="6"/></clipPath><g clip-path="url(#b)">{bar}</g>{legend}'
    summary = (f"{calendar['totalContributions']} contribuições em 12 meses, {active} dias com atividade, "
               f"{projects} projetos públicos. Linguagens: " + ", ".join(f"{n} {v:.0%}" for n, v in top))
    save("activity.svg", 880, 390, summary, body)


if __name__ == "__main__":
    render(fetch(os.environ["GITHUB_TOKEN"]))
