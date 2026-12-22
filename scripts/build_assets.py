# -*- coding: utf-8 -*-
"""Gera os SVGs do README do perfil (cabeçalho, rodapé, botões, cartões e ferramentas).

Uso: python scripts/build_assets.py
Tudo sai em assets/profile/. Para trocar a paleta, edite PALETA; para trocar um
projeto ou um texto, edite PROJETOS / TEXTOS. Os ícones ficam em assets/profile/icons/
(Devicon MIT e Simple Icons CC0, revisões fixadas em docs/ICONS.md).
"""
from __future__ import annotations

import html
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SAIDA = RAIZ / "assets" / "profile"
ICONES = SAIDA / "icons"

# ── Paleta (cores do ambiente do Samuel, 30/11/2026) ─────────────────────────
PALETA = {
    "fundo": "#161817",     # preto-carvão / grafite
    "painel": "#1F2220",    # derivada: um tom acima do fundo
    "creme": "#DDD7CE",     # off-white / creme claro  → texto principal
    "dourado": "#D9AD6A",   # amarelo-dourado quente   → destaque de texto
    "musgo": "#4B5D4E",     # verde-musgo acinzentado  → bordas e botões (nunca texto)
    "folhagem": "#38472A",  # verde-folhagem escuro    → preenchimentos grandes
    "madeira": "#7B5638",   # marrom-madeira médio     → detalhes e separadores
    "apagado": "#A39E95",   # derivada: creme escurecido (texto secundário)
}
P = PALETA
FONTE = "Segoe UI, Helvetica, Arial, sans-serif"
MONO = "Consolas, 'SF Mono', 'Courier New', monospace"

LINKS = {
    "portfolio": "https://portfolio-samuel-8fam.vercel.app",
    "linkedin": "https://www.linkedin.com/in/samuel-pires-767255349/",
    "email": "mailto:samueldevcontato@gmail.com",
    "github": "https://github.com/SamuelzinPires",
}

TEXTOS = {
    "pt": {
        "cargo": "Suporte técnico e dados",
        "stack": "Python · SQL · Airflow · Spark",
        "linha2": "✓ extração · validação Pandera · carga idempotente",
        "linha3": "✓ cerca de 280 dias carregados no PostgreSQL",
        "linha4": "✓ 9 testes passando no CI",
        "etapas": ["Extrair", "Validar", "Carregar"],
        "rodape": "Dados confiáveis, um pipeline de cada vez.",
        "hero_alt": "Terminal escuro rodando o pipeline de energia do Airflow, com o nome Samuel Pires e o cargo Suporte técnico e dados.",
        "rodape_alt": "Rodapé: dados confiáveis, um pipeline de cada vez.",
    },
    "en": {
        "cargo": "Tech support and data",
        "stack": "Python · SQL · Airflow · Spark",
        "linha2": "✓ extract · Pandera validation · idempotent load",
        "linha3": "✓ about 280 days loaded into PostgreSQL",
        "linha4": "✓ 9 tests passing in CI",
        "etapas": ["Extract", "Validate", "Load"],
        "rodape": "Reliable data, one pipeline at a time.",
        "hero_alt": "Dark terminal running the Airflow energy pipeline, with the name Samuel Pires and the title Tech support and data.",
        "rodape_alt": "Footer: reliable data, one pipeline at a time.",
    },
}

PROJETOS = [
    {
        "slug": "airflow",
        "num": "01",
        "repo": "https://github.com/SamuelzinPires/airflow-etl-orchestration_ONS",
        "titulo": {"pt": "Pipeline ETL de Energia com Apache Airflow", "en": "Energy ETL Pipeline with Apache Airflow"},
        "frase": {"pt": "Quanto da energia gerada no Brasil foi renovável, por dia e por subsistema?",
                  "en": "How much of Brazil's generated energy was renewable, per day and per subsystem?"},
        "metricas": [("280", {"pt": "dias com dado gravado", "en": "days of stored data"}),
                     ("9", {"pt": "testes no CI", "en": "tests in CI"})],
        "stack": "Airflow 3 · PostgreSQL · Pandera · Docker · pytest · GitHub Actions",
    },
    {
        "slug": "data-quality",
        "num": "02",
        "repo": "https://github.com/SamuelzinPires/data-quality-engineering",
        "titulo": {"pt": "Data Quality Engineering", "en": "Data Quality Engineering"},
        "frase": {"pt": "Profiling e regras de validação sobre transações reais de varejo.",
                  "en": "Profiling and validation rules on real retail transactions."},
        "metricas": [("541 mil", {"pt": "transações", "en": "transactions"}),
                     ("6", {"pt": "regras de validação", "en": "validation rules"})],
        "metricas_en": [("541K", None), ("6", None)],
        "stack": "Python · DuckDB · Pandera · Pandas",
    },
    {
        "slug": "crud-api",
        "num": "03",
        "repo": "https://github.com/SamuelzinPires/crud-api-data-app",
        "titulo": {"pt": "CRUD API Data Application", "en": "CRUD API Data Application"},
        "frase": {"pt": "API REST com FastAPI e PostgreSQL, com testes e interface em Streamlit.",
                  "en": "REST API with FastAPI and PostgreSQL, tested, with a Streamlit interface."},
        "metricas": [("5", {"pt": "endpoints", "en": "endpoints"}),
                     ("643", {"pt": "vagas carregadas", "en": "job posts loaded"})],
        "stack": "FastAPI · PostgreSQL · SQLAlchemy · Pydantic · pytest · Docker",
    },
    {
        "slug": "northwind",
        "num": "04",
        "repo": "https://github.com/SamuelzinPires/northwind-sql-analytics",
        "titulo": {"pt": "SQL Advanced Analytics — Northwind", "en": "SQL Advanced Analytics — Northwind"},
        "frase": {"pt": "Views de negócio em PostgreSQL com CTEs e Window Functions.",
                  "en": "Business views in PostgreSQL with CTEs and window functions."},
        "metricas": [("7", {"pt": "views de negócio", "en": "business views"}),
                     ("LAG · NTILE", {"pt": "window functions", "en": "window functions"})],
        "stack": "PostgreSQL · CTEs · Window Functions · Docker",
    },
]

# nome no cartão, arquivo do ícone, fonte
FERRAMENTAS = [
    ("Python", "python.svg"), ("PostgreSQL", "postgresql.svg"), ("Pandas", "pandas.svg"),
    ("DuckDB", "si-duckdb.svg"), ("Airflow", "apacheairflow.svg"), ("Docker", "docker.svg"),
    ("GitHub Actions", "githubactions.svg"), ("Linux", "linux.svg"), ("pytest", "pytest.svg"),
    ("Pydantic", "si-pydantic.svg"), ("FastAPI", "fastapi.svg"), ("SQLAlchemy", "sqlalchemy.svg"),
    ("Streamlit", "streamlit.svg"), ("Git", "git.svg"), ("GitHub", "github.svg"),
    ("VS Code", "vscode.svg"), ("Poetry", "poetry.svg"), ("Apache Spark", "apachespark.svg"),
]

BOTOES = {
    # id: {lang: (texto, alt)}
    "lang-pt": {"pt": "Português", "en": "Português"},
    "lang-en": {"pt": "English", "en": "English"},
    "motion": {"pt": "Sem movimento", "en": "No motion"},
    "motion-on": {"pt": "Com movimento", "en": "With motion"},
    "nav-projetos": {"pt": "Projetos", "en": "Projects"},
    "nav-tecnologias": {"pt": "Tecnologias", "en": "Tech stack"},
    "nav-andamento": {"pt": "Em andamento", "en": "In progress"},
    "nav-contato": {"pt": "Contato", "en": "Contact"},
    "code": {"pt": "Ver código", "en": "View code"},
    "portfolio": {"pt": "Portfólio", "en": "Portfolio"},
    "linkedin": {"pt": "LinkedIn", "en": "LinkedIn"},
    "email": {"pt": "E-mail", "en": "E-mail"},
    "github": {"pt": "GitHub", "en": "GitHub"},
}
ATIVO = {"lang-pt": "pt", "lang-en": "en"}  # botão de idioma fica dourado no README do próprio idioma


# ── utilidades ───────────────────────────────────────────────────────────────
def esc(t: str) -> str:
    return html.escape(t, quote=True)


def largura_texto(t: str, tam: float, peso: str = "600") -> float:
    """Estimativa da largura em px (Segoe UI); generosa para não cortar texto."""
    fator = 0.62 if peso in ("600", "700") else 0.56
    largos = sum(1 for c in t if c in "MWmw@")
    estreitos = sum(1 for c in t if c in "iljtf.,:;|!' ")
    return tam * (fator * len(t) + 0.25 * largos - 0.25 * estreitos)


def grava(nome: str, svg: str) -> None:
    caminho = SAIDA / nome
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(svg, encoding="utf-8")


def cabecalho_svg(w: int, h: int, titulo: str, desc: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-labelledby="title desc"><title id="title">{esc(titulo)}</title>'
            f'<desc id="desc">{esc(desc)}</desc>')


def grade(id_: str = "grade") -> str:
    return (f'<pattern id="{id_}" width="28" height="28" patternUnits="userSpaceOnUse">'
            f'<path d="M28 0H0V28" fill="none" stroke="{P["musgo"]}" stroke-opacity=".18"/></pattern>')


REDUZIR = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


# ── cabeçalho ────────────────────────────────────────────────────────────────
def hero(lang: str, mobile: bool, estatico: bool) -> str:
    t = TEXTOS[lang]
    if mobile:
        w, h = 480, 440
        tx, ty, tw, th = 24, 186, 432, 228   # terminal
        nome_x, nome_y = 24, 58
    else:
        w, h = 960, 300
        tx, ty, tw, th = 28, 34, 520, 232
        nome_x, nome_y = 590, 112
    s = [cabecalho_svg(w, h, "Samuel Pires — " + t["cargo"], t["hero_alt"])]
    s.append(f'<defs>{grade()}<clipPath id="term"><rect x="{tx}" y="{ty + 30}" width="{tw}" height="{th - 30}"/></clipPath></defs>')
    if not estatico:
        s.append("<style>"
                 ".m1{animation:m1 12s infinite}.m2{animation:m2 12s infinite}.m3{animation:m3 12s infinite}"
                 ".m4{animation:m4 12s infinite}.m5{animation:m5 12s infinite}.cursor{animation:pisca 1.1s steps(1) infinite}"
                 ".fluxo{animation:fluxo 4.5s linear infinite}.vivo{animation:vivo 12s infinite}"
                 f"@keyframes m1{{0%,4%{{transform:translateX(0)}}4%{{animation-timing-function:steps(38)}}16%,100%{{transform:translateX({tw}px)}}}}"
                 f"@keyframes m2{{0%,20%{{transform:translateX(0)}}26%,100%{{transform:translateX({tw}px)}}}}"
                 f"@keyframes m3{{0%,30%{{transform:translateX(0)}}36%,100%{{transform:translateX({tw}px)}}}}"
                 f"@keyframes m4{{0%,40%{{transform:translateX(0)}}46%,100%{{transform:translateX({tw}px)}}}}"
                 f"@keyframes m5{{0%,50%{{transform:translateX(0)}}51%,100%{{transform:translateX({tw}px)}}}}"
                 "@keyframes pisca{0%{opacity:1}50%{opacity:0}}"
                 "@keyframes fluxo{to{stroke-dashoffset:-260}}"
                 "@keyframes vivo{0%,93%{opacity:1}97%,100%{opacity:0}}"
                 f"{REDUZIR}</style>")
    # fundo
    s.append(f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{P["fundo"]}" stroke="{P["musgo"]}"/>')
    s.append(f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="url(#grade)"/>')
    # terminal
    s.append(f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="10" fill="{P["painel"]}" stroke="{P["musgo"]}"/>')
    s.append(f'<path d="M{tx} {ty + 10}a10 10 0 0 1 10-10h{tw - 20}a10 10 0 0 1 10 10v20H{tx}z" fill="{P["folhagem"]}"/>')
    for i, cor in enumerate((P["madeira"], P["dourado"], P["musgo"])):
        s.append(f'<circle cx="{tx + 18 + i * 16}" cy="{ty + 15}" r="5" fill="{cor}"/>')
    s.append(f'<text x="{tx + tw / 2}" y="{ty + 20}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{P["creme"]}" opacity=".85">samuel@dados: ~/airflow</text>')
    fs = 13.5 if not mobile else 12.2
    lx = tx + 16
    linhas_y = ([ty + 60, ty + 88, ty + 114, ty + 140, ty + 176] if not mobile else [ty + 56, ty + 84, ty + 110, ty + 136, ty + 170])
    cmd = "airflow dags trigger ons_balanco_energia" if not mobile else "airflow dags trigger ons_energia"
    corpo = [
        f'<text x="{lx}" y="{linhas_y[0]}" font-family="{MONO}" font-size="{fs}"><tspan fill="{P["dourado"]}">$</tspan><tspan fill="{P["creme"]}"> {esc(cmd)}</tspan></text>',
        f'<text x="{lx}" y="{linhas_y[1]}" font-family="{MONO}" font-size="{fs}" fill="{P["apagado"]}">{esc(t["linha2"])}</text>',
        f'<text x="{lx}" y="{linhas_y[2]}" font-family="{MONO}" font-size="{fs}" fill="{P["creme"]}">{esc(t["linha3"].replace("289", "289"))}</text>',
        f'<text x="{lx}" y="{linhas_y[3]}" font-family="{MONO}" font-size="{fs}" fill="{P["creme"]}">{esc(t["linha4"])}</text>',
        f'<text x="{lx}" y="{linhas_y[4]}" font-family="{MONO}" font-size="{fs}"><tspan fill="{P["dourado"]}">$</tspan></text>',
        f'<rect class="cursor" x="{lx + 14}" y="{linhas_y[4] - 12}" width="8" height="15" fill="{P["dourado"]}"/>',
    ]
    s.append(f'<g class="vivo" clip-path="url(#term)">' + "".join(corpo))
    if not estatico:
        for i, y in enumerate(linhas_y, 1):
            s.append(f'<rect class="m{i}" x="{tx + 2}" y="{y - 16}" width="{tw - 4}" height="22" fill="{P["painel"]}" '
                     f'style="transform:translateX({tw}px)"/>')
    s.append("</g>")
    # nome, cargo, stack
    ancora = "start"
    s.append(f'<text x="{nome_x}" y="{nome_y}" font-family="{FONTE}" font-size="{34 if not mobile else 32}" font-weight="700" fill="{P["creme"]}" text-anchor="{ancora}">Samuel Pires</text>')
    s.append(f'<text x="{nome_x}" y="{nome_y + 32}" font-family="{FONTE}" font-size="17" font-weight="600" fill="{P["dourado"]}">{esc(t["cargo"])}</text>')
    s.append(f'<text x="{nome_x}" y="{nome_y + 58}" font-family="{MONO}" font-size="13" fill="{P["apagado"]}">{esc(t["stack"])}</text>')
    # mini pipeline
    py = nome_y + 92 if not mobile else nome_y + 72
    if mobile:
        py = ty - 4
        py = nome_y + 66
    bw, gap = (96, 22) if not mobile else (110, 18)
    px0 = nome_x
    if not mobile:
        cx = [px0 + i * (bw + gap) for i in range(3)]
        yb = py
        s.append(f'<path class="fluxo" d="M{cx[0] + bw} {yb + 17}H{cx[1]}M{cx[1] + bw} {yb + 17}H{cx[2]}" fill="none" stroke="{P["dourado"]}" stroke-width="2" stroke-dasharray="6 6"/>')
        for x, rot in zip(cx, t["etapas"]):
            s.append(f'<rect x="{x}" y="{yb}" width="{bw}" height="34" rx="8" fill="{P["painel"]}" stroke="{P["musgo"]}"/>')
            s.append(f'<text x="{x + bw / 2}" y="{yb + 22}" text-anchor="middle" font-family="{FONTE}" font-size="13" font-weight="600" fill="{P["creme"]}">{esc(rot)}</text>')
    else:
        cx = [px0 + i * (bw + gap) for i in range(3)]
        yb = nome_y + 76
        s.append(f'<path class="fluxo" d="M{cx[0] + bw} {yb + 15}H{cx[1]}M{cx[1] + bw} {yb + 15}H{cx[2]}" fill="none" stroke="{P["dourado"]}" stroke-width="2" stroke-dasharray="6 6"/>')
        for x, rot in zip(cx, t["etapas"]):
            s.append(f'<rect x="{x}" y="{yb}" width="{bw}" height="30" rx="8" fill="{P["painel"]}" stroke="{P["musgo"]}"/>')
            s.append(f'<text x="{x + bw / 2}" y="{yb + 20}" text-anchor="middle" font-family="{FONTE}" font-size="12.5" font-weight="600" fill="{P["creme"]}">{esc(rot)}</text>')
    # filete de madeira
    s.append(f'<rect x="{w - 140 if not mobile else 24}" y="{h - 20}" width="{112 if not mobile else 432}" height="2" rx="1" fill="{P["madeira"]}"/>')
    s.append("</svg>")
    return "".join(s)


# ── rodapé ───────────────────────────────────────────────────────────────────
def rodape(lang: str, estatico: bool) -> str:
    t = TEXTOS[lang]
    w, h = 960, 110
    s = [cabecalho_svg(w, h, t["rodape"], t["rodape_alt"])]
    s.append(f"<defs>{grade()}</defs>")
    if not estatico:
        s.append("<style>.pulso{animation:pulso 7s ease-in-out infinite}"
                 "@keyframes pulso{0%{transform:translateX(0)}50%{transform:translateX(700px)}100%{transform:translateX(0)}}"
                 f"{REDUZIR}</style>")
    s.append(f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{P["fundo"]}" stroke="{P["musgo"]}"/>')
    s.append(f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="url(#grade)"/>')
    s.append(f'<path d="M130 38H830" stroke="{P["musgo"]}" stroke-width="2"/>')
    for i in range(6):
        x = 130 + i * 140
        s.append(f'<circle cx="{x}" cy="38" r="6" fill="{P["painel"]}" stroke="{P["madeira"]}" stroke-width="2"/>')
    s.append(f'<circle class="pulso" cx="130" cy="38" r="5" fill="{P["dourado"]}" style="transform:translateX(350px)"/>')
    s.append(f'<text x="480" y="80" text-anchor="middle" font-family="{FONTE}" font-size="17" font-weight="600" fill="{P["creme"]}">{esc(t["rodape"])}</text>')
    s.append("</svg>")
    return "".join(s)


# ── botões ───────────────────────────────────────────────────────────────────
def botao(id_: str, lang: str, estatico: bool) -> tuple[str, int]:
    texto = BOTOES[id_][lang]
    ativo = ATIVO.get(id_) == lang
    seta = id_.startswith(("nav-", "code", "portfolio", "linkedin", "email", "github"))
    tw = largura_texto(texto, 13)
    w = int(round(tw + 36 + (18 if seta else 0)))
    h = 44
    if ativo:
        fundo, borda, cor = P["dourado"], P["dourado"], P["fundo"]
    elif id_.startswith(("motion", "lang")):
        fundo, borda, cor = P["painel"], P["madeira"], P["creme"]
    else:
        fundo, borda, cor = P["musgo"], P["musgo"], P["creme"]
    s = [cabecalho_svg(w, h, texto, f"{texto} — link")]
    if seta and not estatico:
        s.append("<style>.seta{animation:seta 8s ease-in-out infinite}"
                 "@keyframes seta{0%,10%,45%,100%{transform:translateX(0)}22%,32%{transform:translateX(3px)}}"
                 f"{REDUZIR}</style>")
    s.append(f'<rect x="1" y="6" width="{w - 2}" height="32" rx="9" fill="{fundo}" stroke="{borda}"/>')
    tx = 18 + tw / 2
    s.append(f'<text x="{tx:.1f}" y="26.5" text-anchor="middle" font-family="{FONTE}" font-size="13" font-weight="600" fill="{cor}">{esc(texto)}</text>')
    if seta:
        ax = w - 26
        s.append(f'<path class="seta" d="m{ax + 4} 17 5 5-5 5m-6-5h11" fill="none" stroke="{cor}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>')
    s.append("</svg>")
    return "".join(s), w


# ── cartões de projeto ───────────────────────────────────────────────────────
def cartao(proj: dict, lang: str, estatico: bool) -> str:
    w, h = 960, 196
    titulo = proj["titulo"][lang]
    s = [cabecalho_svg(w, h, f'{proj["num"]} / {titulo}', proj["frase"][lang])]
    s.append(f"<defs>{grade()}<clipPath id='traco'><rect x='40' y='58' width='120' height='3'/></clipPath></defs>")
    if not estatico:
        s.append("<style>.varre{animation:varre 6s ease-in-out infinite}"
                 "@keyframes varre{0%,15%{transform:translateX(-120px)}55%,100%{transform:translateX(0)}}"
                 f"{REDUZIR}</style>")
    s.append(f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{P["fundo"]}" stroke="{P["musgo"]}"/>')
    s.append(f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="url(#grade)"/>')
    s.append(f'<rect x="1" y="24" width="6" height="{h - 48}" rx="3" fill="{P["madeira"]}"/>')
    s.append(f'<text x="40" y="46" font-family="{MONO}" font-size="15" fill="{P["dourado"]}">{proj["num"]} /</text>')
    s.append(f'<g clip-path="url(#traco)"><rect class="varre" x="40" y="58" width="120" height="3" fill="{P["dourado"]}"/></g>')
    s.append(f'<text x="40" y="92" font-family="{FONTE}" font-size="25" font-weight="700" fill="{P["creme"]}">{esc(titulo)}</text>')
    s.append(f'<text x="40" y="122" font-family="{FONTE}" font-size="15" fill="{P["apagado"]}">{esc(proj["frase"][lang])}</text>')
    s.append(f'<text x="40" y="164" font-family="{MONO}" font-size="12.5" fill="{P["apagado"]}">{esc(proj["stack"])}</text>')
    # métricas à direita
    mx = 700
    for i, (num, rot) in enumerate(proj["metricas"]):
        if lang == "en" and proj.get("metricas_en"):
            num = proj["metricas_en"][i][0]
        y = 36 + i * 72
        s.append(f'<rect x="{mx}" y="{y}" width="230" height="58" rx="10" fill="{P["painel"]}" stroke="{P["musgo"]}"/>')
        tam = 24 if len(num) <= 7 else 17
        s.append(f'<text x="{mx + 16}" y="{y + 27}" font-family="{FONTE}" font-size="{tam}" font-weight="700" fill="{P["dourado"]}">{esc(num)}</text>')
        s.append(f'<text x="{mx + 16}" y="{y + 47}" font-family="{FONTE}" font-size="13" fill="{P["creme"]}">{esc(rot[lang])}</text>')
    s.append("</svg>")
    return "".join(s)


# ── ferramentas (o mesmo modelo de cartão com o logo num quadrado claro) ──────
def carrega_icone(arquivo: str) -> tuple[str, str]:
    bruto = (ICONES / arquivo).read_text(encoding="utf-8")
    vb = re.search(r'viewBox="([^"]+)"', bruto).group(1)
    miolo = re.sub(r"^.*?<svg[^>]*>", "", bruto, count=1, flags=re.S)
    miolo = re.sub(r"</svg>\s*$", "", miolo.strip(), flags=re.S)
    miolo = re.sub(r"<title>.*?</title>", "", miolo, flags=re.S)
    if arquivo.startswith("si-"):  # Simple Icons é monocromático: usa o grafite sobre o quadrado claro
        miolo = f'<g fill="{P["fundo"]}">{miolo}</g>'
    return vb, miolo


def ferramenta(nome: str, arquivo: str) -> str:
    w, h = 150, 70
    vb, miolo = carrega_icone(arquivo)
    s = [cabecalho_svg(w, h, nome, f"{nome} — ícone da tecnologia")]
    s.append(f'<rect x="1" y="2" width="148" height="66" rx="10" fill="{P["painel"]}" stroke="{P["musgo"]}"/>')
    s.append(f'<rect x="8" y="13" width="44" height="44" rx="9" fill="{P["creme"]}"/>')
    s.append(f'<svg x="14" y="19" width="32" height="32" viewBox="{vb}">{miolo}</svg>')
    tam = 13 if len(nome) <= 10 else 11.5
    s.append(f'<text x="62" y="40" font-family="{FONTE}" font-size="{tam}" font-weight="600" fill="{P["creme"]}">{esc(nome)}</text>')
    s.append("</svg>")
    return "".join(s)


def slug(nome: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", nome.lower()).strip("-")


# ── execução ─────────────────────────────────────────────────────────────────
def main() -> dict:
    larguras = {}
    for lang in ("pt", "en"):
        for estatico in (False, True):
            suf = "-static" if estatico else ""
            grava(f"hero-{lang}{suf}.svg", hero(lang, False, estatico))
            grava(f"hero-{lang}-mobile{suf}.svg", hero(lang, True, estatico))
            grava(f"footer-{lang}{suf}.svg", rodape(lang, estatico))
            for id_ in BOTOES:
                svg, w = botao(id_, lang, estatico)
                grava(f"links/{id_}-{lang}{suf}.svg", svg)
                larguras[f"{id_}-{lang}"] = w
            for proj in PROJETOS:
                grava(f"projects/{proj['slug']}-{lang}{suf}.svg", cartao(proj, lang, estatico))
    for nome, arquivo in FERRAMENTAS:
        grava(f"toolkit/{slug(nome)}.svg", ferramenta(nome, arquivo))
    return larguras


if __name__ == "__main__":
    ws = main()
    print("ok:", len(list(SAIDA.rglob("*.svg"))), "SVGs")
