# -*- coding: utf-8 -*-
"""Gera README.md, README.en.md, README.static.md e README.en.static.md.

Uso: python scripts/build_assets.py && python scripts/build_readmes.py
Os textos dos projetos e das seções ficam aqui; cores e SVGs ficam em build_assets.py.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_assets as BA  # noqa: E402

RAIZ = BA.RAIZ
A = "assets/profile"

UI = {
    "pt": {
        "readme": "README.md", "static": "README.static.md",
        "lang_alt": {"pt": "Ler em português", "en": "Read in English"},
        "motion_alt": "Sem movimento", "motion_on_alt": "Com movimento",
        "subtitulo": "**Suporte técnico e dados · Buscando a primeira vaga em TI · Goiânia, GO · Sistemas de Informação (UniALFA)**",
        "sobre": ("Estudante de Sistemas de Informação, procuro minha **primeira vaga em tecnologia** (estágio, suporte técnico/service desk ou dados júnior). "
                  "Venho do atendimento, da manutenção de celulares e do ERP, e construo pipelines de dados com **Python, SQL e Apache Airflow**, "
                  "com atenção à qualidade do dado e aos testes. Agora estudo **Spark e Delta Lake** num projeto sobre a base aberta do CNPJ."),
        "nav": [("nav-projetos", "#projetos-em-destaque", "Projetos"), ("nav-tecnologias", "#tecnologias", "Tecnologias"),
                ("nav-andamento", "#em-andamento", "Em andamento"), ("nav-contato", "#contato", "Contato")],
        "h_proj": "Projetos em destaque", "h_tec": "Tecnologias", "h_and": "Em andamento", "h_cont": "Contato",
        "outros": "**Outros:**",
        "grupos": ["Dados", "Orquestração e infraestrutura", "Qualidade, APIs e apps", "Ferramentas", "Em estudo"],
        "texto_tec": "Também uso **Pandera** (validação de dados) e estudo **Delta Lake** junto com o Spark.",
        "creditos": "Créditos dos ícones",
        "and_resumo": "O que estou construindo agora",
        "and_texto": ("O Radar de Empresas é o meu projeto principal: um lakehouse com camadas bronze, prata e ouro, "
                      "histórico com MERGE e orquestração no Airflow 3. O código é escrito por mim, sem IA. apenas para conversação básica"),
        "cont_texto": "Para conversar sobre vagas, suporte, dados ou projetos:",
        "estaticos": "Cabeçalho sem animação", "rodape_est": "Rodapé sem animação",
        "codigo_alt": "Ver código",
    },
    "en": {
        "readme": "README.en.md", "static": "README.en.static.md",
        "lang_alt": {"pt": "Ler em português", "en": "Read in English"},
        "motion_alt": "No motion", "motion_on_alt": "With motion",
        "subtitulo": "**Tech support and data · Looking for my first IT job · Goiânia, Brazil · Information Systems student (UniALFA)**",
        "sobre": ("I'm an Information Systems student looking for my **first tech job** (internship, tech support/service desk or junior data). "
                  "I come from customer service, phone repair and ERP work, and I build data pipelines with **Python, SQL and Apache Airflow**, "
                  "focusing on data quality and tests. I'm currently learning **Spark and Delta Lake** in a project on Brazil's open company registry (CNPJ)."),
        "nav": [("nav-projetos", "#featured-projects", "Projects"), ("nav-tecnologias", "#tech-stack", "Tech stack"),
                ("nav-andamento", "#in-progress", "In progress"), ("nav-contato", "#contact", "Contact")],
        "h_proj": "Featured projects", "h_tec": "Tech stack", "h_and": "In progress", "h_cont": "Contact",
        "outros": "**Other projects:**",
        "grupos": ["Data", "Orchestration and infrastructure", "Quality, APIs and apps", "Tools", "Learning"],
        "texto_tec": "I also use **Pandera** (data validation) and I'm learning **Delta Lake** together with Spark.",
        "creditos": "Icon credits",
        "and_resumo": "What I'm building now",
        "and_texto": ("Radar de Empresas is my main project: a lakehouse with bronze, silver and gold layers, "
                      "history with MERGE and orchestration on Airflow 3. I write the code myself, without AI."),
        "cont_texto": "Happy to talk about jobs, support, data or projects:",
        "estaticos": "Header without animation", "rodape_est": "Footer without animation",
        "codigo_alt": "View code",
    },
}

DESCRICOES = {
    "airflow": {
        "pt": ("Pipeline orquestrado com **Airflow 3** sobre o balanço de energia do ONS. Valida com **Pandera**, "
               "carrega de forma **idempotente** no PostgreSQL (DELETE + INSERT por data, numa transação), tem retry "
               "testado com falha forçada, **backfill** de ~280 dias e testes com pytest rodando no **CI**."),
        "en": ("Pipeline orchestrated with **Airflow 3** on ONS energy balance data. It validates with **Pandera**, loads "
               "**idempotently** into PostgreSQL (DELETE + INSERT per date, in one transaction), has retries tested with "
               "forced failures, a ~280-day **backfill** and pytest tests running in **CI**."),
    },
    "data-quality": {
        "pt": ("Qualidade de dados sobre **541 mil transações** reais (Online Retail): profiling com DuckDB e **6 regras** "
               "em Pandera (completude, faixa, formato e unicidade), com relatório de todas as violações."),
        "en": ("Data quality on **541K real transactions** (Online Retail): profiling with DuckDB and **6 rules** in "
               "Pandera (completeness, range, format and uniqueness), with a report of every violation found."),
    },
    "crud-api": {
        "pt": ("API REST com **FastAPI** e PostgreSQL (5 endpoints), validação com Pydantic, testes com pytest e "
               "interface em Streamlit. Carrega as 643 vagas coletadas pelo ETL Vagas Tech."),
        "en": ("REST API with **FastAPI** and PostgreSQL (5 endpoints), Pydantic validation, pytest tests and a Streamlit "
               "interface. It loads the 643 job posts collected by the ETL Vagas Tech project."),
    },
    "northwind": {
        "pt": "7 views de negócio em PostgreSQL com CTEs e Window Functions (LAG, NTILE, SUM OVER), em Docker.",
        "en": "7 business views in PostgreSQL with CTEs and window functions (LAG, NTILE, SUM OVER), in Docker.",
    },
}

OUTROS = [
    ("Data Project Foundations", "https://github.com/SamuelzinPires/data-project-foundations",
     {"pt": "pytest + Poetry + CI", "en": "pytest + Poetry + CI"}),
    ("ETL Vagas Tech", "https://github.com/SamuelzinPires/etl-vagas-tech",
     {"pt": "API JSON paginada → SQLite", "en": "paginated JSON API → SQLite"}),
    ("FinOps Pessoal", "https://github.com/SamuelzinPires/finops-data-engineering",
     {"pt": "ETL + Streamlit", "en": "ETL + Streamlit"}),
    ("Pipeline ELT AgroTech", "https://github.com/SamuelzinPires/Projeto-agro-elt-pipeline-aws",
     {"pt": "camadas bronze/prata/ouro em Parquet", "en": "bronze/silver/gold layers in Parquet"}),
]

GRUPOS = [
    ["Python", "PostgreSQL", "Pandas", "DuckDB"],
    ["Airflow", "Docker", "GitHub Actions", "Linux"],
    ["pytest", "Pydantic", "FastAPI", "SQLAlchemy", "Streamlit"],
    ["Git", "GitHub", "VS Code", "Poetry"],
    ["Apache Spark"],
]


def btn(id_: str, lang: str, est: bool, href: str, alt: str) -> str:
    _, w = BA.botao(id_, lang, est)
    suf = "-static" if est else ""
    return f'<a href="{href}"><img src="{A}/links/{id_}-{lang}{suf}.svg" width="{w}" height="44" alt="{alt}" /></a>'


def readme(lang: str, est: bool) -> str:
    u = UI[lang]
    suf = "-static" if est else ""
    alvo_pt = UI["pt"]["static" if est else "readme"]
    alvo_en = UI["en"]["static" if est else "readme"]
    out = []
    # idioma + movimento
    linha = [btn("lang-pt", lang, est, alvo_pt, u["lang_alt"]["pt"]), btn("lang-en", lang, est, alvo_en, u["lang_alt"]["en"])]
    if est:
        linha.append(btn("motion-on", lang, est, u["readme"], u["motion_on_alt"]))
    else:
        linha.append(btn("motion", lang, est, u["static"], u["motion_alt"]))
    out.append('<p align="right">' + " ".join(linha) + "</p>\n")
    # cabeçalho
    t = BA.TEXTOS[lang]
    out.append(f'<p align="center"><picture><source media="(max-width: 600px)" srcset="{A}/hero-{lang}-mobile{suf}.svg" />'
               f'<img src="{A}/hero-{lang}{suf}.svg" width="960" alt="{t["hero_alt"]}" /></picture></p>\n')
    out.append("# Samuel Pires\n")
    out.append(u["subtitulo"] + "\n")
    out.append(u["sobre"] + "\n")
    out.append("<p>" + btn("portfolio", lang, est, BA.LINKS["portfolio"], "Portfólio" if lang == "pt" else "Portfolio") + "</p>\n")
    out.append("<p>\n" + "\n".join(btn(i, lang, est, h, alt) for i, h, alt in u["nav"]) + "\n</p>\n")
    # projetos
    out.append(f"## {u['h_proj']}\n")
    for p in BA.PROJETOS:
        titulo = p["titulo"][lang]
        out.append(f"### {p['num']} / {titulo}\n")
        out.append(f"[![{titulo} — {p['frase'][lang]}]({A}/projects/{p['slug']}-{lang}{suf}.svg)]({p['repo']})\n")
        out.append(DESCRICOES[p["slug"]][lang] + "\n")
        out.append("<p>" + btn("code", lang, est, p["repo"], u["codigo_alt"]) + "</p>\n")
    out.append(u["outros"] + " " + " · ".join(f"[{n}]({h}) ({d[lang]})" for n, h, d in OUTROS) + "\n")
    # tecnologias
    out.append(f"## {u['h_tec']}\n")
    for nome_grupo, itens in zip(u["grupos"], GRUPOS):
        out.append(f"### {nome_grupo}\n")
        out.append("<p>\n" + "\n".join(f'<img src="{A}/toolkit/{BA.slug(n)}.svg" width="150" height="70" alt="{n}" />' for n in itens) + "\n</p>\n")
    out.append(u["texto_tec"] + "\n")
    out.append(f"<sub>[{u['creditos']}](docs/ICONS.md)</sub>\n")
    # em andamento
    out.append(f"## {u['h_and']}\n")
    out.append(f"<details>\n<summary>{u['and_resumo']}</summary>\n")
    if lang == "pt":
        arvore = ("samuel@dados:~/projetos\n"
                  "├── Radar de Empresas  → Spark + Delta Lake + Airflow sobre a base aberta do CNPJ\n"
                  "└── Portfólio          → V2 no ar: portfolio-samuel-8fam.vercel.app")
    else:
        arvore = ("samuel@dados:~/projects\n"
                  "├── Radar de Empresas  → Spark + Delta Lake + Airflow on Brazil's open CNPJ data\n"
                  "└── Portfolio          → V2 live: portfolio-samuel-8fam.vercel.app")
    out.append(f"```text\n{arvore}\n```\n")
    out.append(u["and_texto"] + "\n\n</details>\n")
    # contato
    out.append(f"## {u['h_cont']}\n")
    out.append(u["cont_texto"] + "\n")
    out.append("<p>" + " ".join([
        btn("linkedin", lang, est, BA.LINKS["linkedin"], "LinkedIn"),
        btn("email", lang, est, BA.LINKS["email"], "E-mail"),
        btn("github", lang, est, BA.LINKS["github"], "GitHub"),
        btn("portfolio", lang, est, BA.LINKS["portfolio"], "Portfólio" if lang == "pt" else "Portfolio"),
    ]) + "</p>\n")
    out.append("`samueldevcontato@gmail.com` · `@SamuelzinPires`\n")
    out.append(f'<p align="center"><img src="{A}/footer-{lang}{suf}.svg" width="960" alt="{t["rodape_alt"]}" /></p>\n')
    if not est:
        out.append(f'<p align="center"><a href="{A}/hero-{lang}-static.svg">{u["estaticos"]}</a> · '
                   f'<a href="{A}/footer-{lang}-static.svg">{u["rodape_est"]}</a></p>\n')
    return "\n".join(out)


def main() -> None:
    for lang in ("pt", "en"):
        for est in (False, True):
            nome = UI[lang]["static" if est else "readme"]
            (RAIZ / nome).write_text(readme(lang, est), encoding="utf-8")
    print("ok: 4 READMEs")


if __name__ == "__main__":
    main()
