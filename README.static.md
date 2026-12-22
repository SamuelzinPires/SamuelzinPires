<p align="right"><a href="README.static.md"><img src="assets/profile/links/lang-pt-pt-static.svg" width="105" height="44" alt="Ler em português" /></a> <a href="README.en.static.md"><img src="assets/profile/links/lang-en-pt-static.svg" width="86" height="44" alt="Read in English" /></a> <a href="README.md"><img src="assets/profile/links/motion-on-pt-static.svg" width="141" height="44" alt="Com movimento" /></a></p>

<p align="center"><picture><source media="(max-width: 600px)" srcset="assets/profile/hero-pt-mobile-static.svg" /><img src="assets/profile/hero-pt-static.svg" width="960" alt="Terminal escuro rodando o pipeline de energia do Airflow, com o nome Samuel Pires e o cargo Suporte técnico e dados." /></picture></p>

# Samuel Pires

**Suporte técnico e dados · Buscando a primeira vaga em TI · Goiânia, GO · Sistemas de Informação (UniALFA)**

Estudante de Sistemas de Informação, procuro minha **primeira vaga em tecnologia** (estágio, suporte técnico/service desk ou dados júnior). Venho do atendimento, da manutenção de celulares e do ERP, e construo pipelines de dados com **Python, SQL e Apache Airflow**, com atenção à qualidade do dado e aos testes. Agora estudo **Spark e Delta Lake** num projeto sobre a base aberta do CNPJ.

<p><a href="https://portfolio-samuel-8fam.vercel.app"><img src="assets/profile/links/portfolio-pt-static.svg" width="114" height="44" alt="Portfólio" /></a></p>

<p>
<a href="#projetos-em-destaque"><img src="assets/profile/links/nav-projetos-pt-static.svg" width="112" height="44" alt="Projetos" /></a>
<a href="#tecnologias"><img src="assets/profile/links/nav-tecnologias-pt-static.svg" width="136" height="44" alt="Tecnologias" /></a>
<a href="#em-andamento"><img src="assets/profile/links/nav-andamento-pt-static.svg" width="151" height="44" alt="Em andamento" /></a>
<a href="#contato"><img src="assets/profile/links/nav-contato-pt-static.svg" width="104" height="44" alt="Contato" /></a>
</p>

## Projetos em destaque

### 01 / Pipeline ETL de Energia com Apache Airflow

[![Pipeline ETL de Energia com Apache Airflow — Quanto da energia gerada no Brasil foi renovável, por dia e por subsistema?](assets/profile/projects/airflow-pt-static.svg)](https://github.com/SamuelzinPires/airflow-etl-orchestration_ONS)

Pipeline orquestrado com **Airflow 3** sobre o balanço de energia do ONS. Valida com **Pandera**, carrega de forma **idempotente** no PostgreSQL (DELETE + INSERT por data, numa transação), tem retry testado com falha forçada, **backfill** de ~280 dias e testes com pytest rodando no **CI**.

<p><a href="https://github.com/SamuelzinPires/airflow-etl-orchestration_ONS"><img src="assets/profile/links/code-pt-static.svg" width="128" height="44" alt="Ver código" /></a></p>

### 02 / Data Quality Engineering

[![Data Quality Engineering — Profiling e regras de validação sobre transações reais de varejo.](assets/profile/projects/data-quality-pt-static.svg)](https://github.com/SamuelzinPires/data-quality-engineering)

Qualidade de dados sobre **541 mil transações** reais (Online Retail): profiling com DuckDB e **6 regras** em Pandera (completude, faixa, formato e unicidade), com relatório de todas as violações.

<p><a href="https://github.com/SamuelzinPires/data-quality-engineering"><img src="assets/profile/links/code-pt-static.svg" width="128" height="44" alt="Ver código" /></a></p>

### 03 / CRUD API Data Application

[![CRUD API Data Application — API REST com FastAPI e PostgreSQL, com testes e interface em Streamlit.](assets/profile/projects/crud-api-pt-static.svg)](https://github.com/SamuelzinPires/crud-api-data-app)

API REST com **FastAPI** e PostgreSQL (5 endpoints), validação com Pydantic, testes com pytest e interface em Streamlit. Carrega as 643 vagas coletadas pelo ETL Vagas Tech.

<p><a href="https://github.com/SamuelzinPires/crud-api-data-app"><img src="assets/profile/links/code-pt-static.svg" width="128" height="44" alt="Ver código" /></a></p>

### 04 / SQL Advanced Analytics — Northwind

[![SQL Advanced Analytics — Northwind — Views de negócio em PostgreSQL com CTEs e Window Functions.](assets/profile/projects/northwind-pt-static.svg)](https://github.com/SamuelzinPires/northwind-sql-analytics)

7 views de negócio em PostgreSQL com CTEs e Window Functions (LAG, NTILE, SUM OVER), em Docker.

<p><a href="https://github.com/SamuelzinPires/northwind-sql-analytics"><img src="assets/profile/links/code-pt-static.svg" width="128" height="44" alt="Ver código" /></a></p>

**Outros:** [Data Project Foundations](https://github.com/SamuelzinPires/data-project-foundations) (pytest + Poetry + CI) · [ETL Vagas Tech](https://github.com/SamuelzinPires/etl-vagas-tech) (API JSON paginada → SQLite) · [FinOps Pessoal](https://github.com/SamuelzinPires/finops-data-engineering) (ETL + Streamlit) · [Pipeline ELT AgroTech](https://github.com/SamuelzinPires/Projeto-agro-elt-pipeline-aws) (camadas bronze/prata/ouro em Parquet)

## Tecnologias

### Dados

<p>
<img src="assets/profile/toolkit/python.svg" width="150" height="70" alt="Python" />
<img src="assets/profile/toolkit/postgresql.svg" width="150" height="70" alt="PostgreSQL" />
<img src="assets/profile/toolkit/pandas.svg" width="150" height="70" alt="Pandas" />
<img src="assets/profile/toolkit/duckdb.svg" width="150" height="70" alt="DuckDB" />
</p>

### Orquestração e infraestrutura

<p>
<img src="assets/profile/toolkit/airflow.svg" width="150" height="70" alt="Airflow" />
<img src="assets/profile/toolkit/docker.svg" width="150" height="70" alt="Docker" />
<img src="assets/profile/toolkit/github-actions.svg" width="150" height="70" alt="GitHub Actions" />
<img src="assets/profile/toolkit/linux.svg" width="150" height="70" alt="Linux" />
</p>

### Qualidade, APIs e apps

<p>
<img src="assets/profile/toolkit/pytest.svg" width="150" height="70" alt="pytest" />
<img src="assets/profile/toolkit/pydantic.svg" width="150" height="70" alt="Pydantic" />
<img src="assets/profile/toolkit/fastapi.svg" width="150" height="70" alt="FastAPI" />
<img src="assets/profile/toolkit/sqlalchemy.svg" width="150" height="70" alt="SQLAlchemy" />
<img src="assets/profile/toolkit/streamlit.svg" width="150" height="70" alt="Streamlit" />
</p>

### Ferramentas

<p>
<img src="assets/profile/toolkit/git.svg" width="150" height="70" alt="Git" />
<img src="assets/profile/toolkit/github.svg" width="150" height="70" alt="GitHub" />
<img src="assets/profile/toolkit/vs-code.svg" width="150" height="70" alt="VS Code" />
<img src="assets/profile/toolkit/poetry.svg" width="150" height="70" alt="Poetry" />
</p>

### Em estudo

<p>
<img src="assets/profile/toolkit/apache-spark.svg" width="150" height="70" alt="Apache Spark" />
</p>

Também uso **Pandera** (validação de dados) e estudo **Delta Lake** junto com o Spark.

<sub>[Créditos dos ícones](docs/ICONS.md)</sub>

## Em andamento

<details>
<summary>O que estou construindo agora</summary>

```text
samuel@dados:~/projetos
├── Radar de Empresas  → Spark + Delta Lake + Airflow sobre a base aberta do CNPJ
└── Portfólio          → V2 no ar: portfolio-samuel-8fam.vercel.app
```

O Radar de Empresas é o meu projeto principal: um lakehouse com camadas bronze, prata e ouro, histórico com MERGE e orquestração no Airflow 3. O código é escrito por mim, sem IA. apenas para conversação básica

</details>

## Contato

Para conversar sobre vagas, suporte, dados ou projetos:

<p><a href="https://www.linkedin.com/in/samuel-pires-767255349/"><img src="assets/profile/links/linkedin-pt-static.svg" width="115" height="44" alt="LinkedIn" /></a> <a href="mailto:samueldevcontato@gmail.com"><img src="assets/profile/links/email-pt-static.svg" width="99" height="44" alt="E-mail" /></a> <a href="https://github.com/SamuelzinPires"><img src="assets/profile/links/github-pt-static.svg" width="96" height="44" alt="GitHub" /></a> <a href="https://portfolio-samuel-8fam.vercel.app"><img src="assets/profile/links/portfolio-pt-static.svg" width="114" height="44" alt="Portfólio" /></a></p>

`samueldevcontato@gmail.com` · `@SamuelzinPires`

<p align="center"><img src="assets/profile/footer-pt-static.svg" width="960" alt="Rodapé: dados confiáveis, um pipeline de cada vez." /></p>
