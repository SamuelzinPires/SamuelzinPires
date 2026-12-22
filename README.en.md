<p align="right"><a href="README.md"><img src="assets/profile/links/lang-pt-en.svg" width="105" height="44" alt="Ler em português" /></a> <a href="README.en.md"><img src="assets/profile/links/lang-en-en.svg" width="86" height="44" alt="Read in English" /></a> <a href="README.en.static.md"><img src="assets/profile/links/motion-en.svg" width="102" height="44" alt="No motion" /></a></p>

<p align="center"><picture><source media="(max-width: 600px)" srcset="assets/profile/hero-en-mobile.svg" /><img src="assets/profile/hero-en.svg" width="960" alt="Dark terminal running the Airflow energy pipeline, with the name Samuel Pires and the title Tech support and data." /></picture></p>

# Samuel Pires

**Tech support and data · Looking for my first IT job · Goiânia, Brazil · Information Systems student (UniALFA)**

I'm an Information Systems student looking for my **first tech job** (internship, tech support/service desk or junior data). I come from customer service, phone repair and ERP work, and I build data pipelines with **Python, SQL and Apache Airflow**, focusing on data quality and tests. I'm currently learning **Spark and Delta Lake** in a project on Brazil's open company registry (CNPJ).

<p><a href="https://portfolio-samuel-8fam.vercel.app"><img src="assets/profile/links/portfolio-en.svg" width="114" height="44" alt="Portfolio" /></a></p>

<p>
<a href="#featured-projects"><img src="assets/profile/links/nav-projetos-en.svg" width="112" height="44" alt="Projects" /></a>
<a href="#tech-stack"><img src="assets/profile/links/nav-tecnologias-en.svg" width="128" height="44" alt="Tech stack" /></a>
<a href="#in-progress"><img src="assets/profile/links/nav-andamento-en.svg" width="139" height="44" alt="In progress" /></a>
<a href="#contact"><img src="assets/profile/links/nav-contato-en.svg" width="104" height="44" alt="Contact" /></a>
</p>

## Featured projects

### 01 / Energy ETL Pipeline with Apache Airflow

[![Energy ETL Pipeline with Apache Airflow — How much of Brazil's generated energy was renewable, per day and per subsystem?](assets/profile/projects/airflow-en.svg)](https://github.com/SamuelzinPires/airflow-etl-orchestration_ONS)

Pipeline orchestrated with **Airflow 3** on ONS energy balance data. It validates with **Pandera**, loads **idempotently** into PostgreSQL (DELETE + INSERT per date, in one transaction), has retries tested with forced failures, a ~280-day **backfill** and pytest tests running in **CI**.

<p><a href="https://github.com/SamuelzinPires/airflow-etl-orchestration_ONS"><img src="assets/profile/links/code-en.svg" width="123" height="44" alt="View code" /></a></p>

### 02 / Data Quality Engineering

[![Data Quality Engineering — Profiling and validation rules on real retail transactions.](assets/profile/projects/data-quality-en.svg)](https://github.com/SamuelzinPires/data-quality-engineering)

Data quality on **541K real transactions** (Online Retail): profiling with DuckDB and **6 rules** in Pandera (completeness, range, format and uniqueness), with a report of every violation found.

<p><a href="https://github.com/SamuelzinPires/data-quality-engineering"><img src="assets/profile/links/code-en.svg" width="123" height="44" alt="View code" /></a></p>

### 03 / CRUD API Data Application

[![CRUD API Data Application — REST API with FastAPI and PostgreSQL, tested, with a Streamlit interface.](assets/profile/projects/crud-api-en.svg)](https://github.com/SamuelzinPires/crud-api-data-app)

REST API with **FastAPI** and PostgreSQL (5 endpoints), Pydantic validation, pytest tests and a Streamlit interface. It loads the 643 job posts collected by the ETL Vagas Tech project.

<p><a href="https://github.com/SamuelzinPires/crud-api-data-app"><img src="assets/profile/links/code-en.svg" width="123" height="44" alt="View code" /></a></p>

### 04 / SQL Advanced Analytics — Northwind

[![SQL Advanced Analytics — Northwind — Business views in PostgreSQL with CTEs and window functions.](assets/profile/projects/northwind-en.svg)](https://github.com/SamuelzinPires/northwind-sql-analytics)

7 business views in PostgreSQL with CTEs and window functions (LAG, NTILE, SUM OVER), in Docker.

<p><a href="https://github.com/SamuelzinPires/northwind-sql-analytics"><img src="assets/profile/links/code-en.svg" width="123" height="44" alt="View code" /></a></p>

**Other projects:** [Data Project Foundations](https://github.com/SamuelzinPires/data-project-foundations) (pytest + Poetry + CI) · [ETL Vagas Tech](https://github.com/SamuelzinPires/etl-vagas-tech) (paginated JSON API → SQLite) · [FinOps Pessoal](https://github.com/SamuelzinPires/finops-data-engineering) (ETL + Streamlit) · [Pipeline ELT AgroTech](https://github.com/SamuelzinPires/Projeto-agro-elt-pipeline-aws) (bronze/silver/gold layers in Parquet)

## Tech stack

### Data

<p>
<img src="assets/profile/toolkit/python.svg" width="150" height="70" alt="Python" />
<img src="assets/profile/toolkit/postgresql.svg" width="150" height="70" alt="PostgreSQL" />
<img src="assets/profile/toolkit/pandas.svg" width="150" height="70" alt="Pandas" />
<img src="assets/profile/toolkit/duckdb.svg" width="150" height="70" alt="DuckDB" />
</p>

### Orchestration and infrastructure

<p>
<img src="assets/profile/toolkit/airflow.svg" width="150" height="70" alt="Airflow" />
<img src="assets/profile/toolkit/docker.svg" width="150" height="70" alt="Docker" />
<img src="assets/profile/toolkit/github-actions.svg" width="150" height="70" alt="GitHub Actions" />
<img src="assets/profile/toolkit/linux.svg" width="150" height="70" alt="Linux" />
</p>

### Quality, APIs and apps

<p>
<img src="assets/profile/toolkit/pytest.svg" width="150" height="70" alt="pytest" />
<img src="assets/profile/toolkit/pydantic.svg" width="150" height="70" alt="Pydantic" />
<img src="assets/profile/toolkit/fastapi.svg" width="150" height="70" alt="FastAPI" />
<img src="assets/profile/toolkit/sqlalchemy.svg" width="150" height="70" alt="SQLAlchemy" />
<img src="assets/profile/toolkit/streamlit.svg" width="150" height="70" alt="Streamlit" />
</p>

### Tools

<p>
<img src="assets/profile/toolkit/git.svg" width="150" height="70" alt="Git" />
<img src="assets/profile/toolkit/github.svg" width="150" height="70" alt="GitHub" />
<img src="assets/profile/toolkit/vs-code.svg" width="150" height="70" alt="VS Code" />
<img src="assets/profile/toolkit/poetry.svg" width="150" height="70" alt="Poetry" />
</p>

### Learning

<p>
<img src="assets/profile/toolkit/apache-spark.svg" width="150" height="70" alt="Apache Spark" />
</p>

I also use **Pandera** (data validation) and I'm learning **Delta Lake** together with Spark.

<sub>[Icon credits](docs/ICONS.md)</sub>

## In progress

<details>
<summary>What I'm building now</summary>

```text
samuel@dados:~/projects
├── Radar de Empresas  → Spark + Delta Lake + Airflow on Brazil's open CNPJ data
└── Portfolio          → V2 live: portfolio-samuel-8fam.vercel.app
```

Radar de Empresas is my main project: a lakehouse with bronze, silver and gold layers, history with MERGE and orchestration on Airflow 3. I write the code myself, without AI.

</details>

## Contact

Happy to talk about jobs, support, data or projects:

<p><a href="https://www.linkedin.com/in/samuel-pires-767255349/"><img src="assets/profile/links/linkedin-en.svg" width="115" height="44" alt="LinkedIn" /></a> <a href="mailto:samueldevcontato@gmail.com"><img src="assets/profile/links/email-en.svg" width="99" height="44" alt="E-mail" /></a> <a href="https://github.com/SamuelzinPires"><img src="assets/profile/links/github-en.svg" width="96" height="44" alt="GitHub" /></a> <a href="https://portfolio-samuel-8fam.vercel.app"><img src="assets/profile/links/portfolio-en.svg" width="114" height="44" alt="Portfolio" /></a></p>

`samueldevcontato@gmail.com` · `@SamuelzinPires`

<p align="center"><img src="assets/profile/footer-en.svg" width="960" alt="Footer: reliable data, one pipeline at a time." /></p>

<p align="center"><a href="assets/profile/hero-en-static.svg">Header without animation</a> · <a href="assets/profile/footer-en-static.svg">Footer without animation</a></p>
