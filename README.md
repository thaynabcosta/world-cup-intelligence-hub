# ⚽ World Cup Intelligence Hub
## Hub de Inteligência da Copa do Mundo

Technical Assessment developed for the **Python Automation Engineer** position at **FPF Tech**.

Desafio técnico desenvolvido para o processo seletivo da vaga de **Python Automation Engineer** na **FPF Tech**.

---

# 📌 Project Overview
## Visão Geral

This project implements an automated ETL pipeline that collects, processes, analyzes and persists FIFA World Cup data.

Este projeto implementa um pipeline ETL automatizado capaz de coletar, transformar, analisar e persistir dados históricos da Copa do Mundo FIFA.

The application combines data obtained from an external API with the current FIFA World Ranking extracted through web automation.

A aplicação combina dados obtidos por uma API com o Ranking Mundial da FIFA extraído por automação web.

---

# 🎯 Objectives
## Objetivos

- Consume World Cup historical match data from API-Football.
- Transform and clean the collected data using Pandas.
- Perform exploratory analysis over the dataset.
- Scrape the FIFA Men's World Ranking using Playwright.
- Merge both datasets.
- Store the final dataset into PostgreSQL.
- Generate a text report containing the analysis results.

---

# 🏗️ Project Architecture
## Arquitetura do Projeto

The project was organized following layered architecture concepts inspired by **Clean Architecture** and **SOLID** principles.

O projeto foi organizado seguindo uma arquitetura em camadas inspirada em **Clean Architecture** e princípios **SOLID**.

```
.
├── data/
│   ├── fifa_ranking.csv
│   └── world_cup_matches.json
│
├── reports/
│   └── world_cup_analysis_report.txt
│
├── src/
│
│   ├── application/
│   │   ├── analyzers/
│   │   ├── cleaners/
│   │   ├── services/
│   │   └── transformers/
│   │
│   ├── infrastructure/
│   │   ├── api/
│   │   ├── database/
│   │   └── web/
│   │
│   └── presentation/
│       └── reports/
│
├── main.py
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

---

# 🚀 Technologies
## Tecnologias

- Python 3.13
- Pandas
- Playwright
- PostgreSQL
- Docker
- Docker Compose
- Psycopg 3
- python-dotenv

---

# 📋 Features
## Funcionalidades

### ✅ Task 1 — API Consumption & Data Processing
### Tarefa 1 — Consumo de API e Processamento

- API-Football integration
- Historical World Cup matches extraction
- JSON generation
- Data transformation with Pandas
- Data cleaning
- Exploratory analysis
- Match statistics
- Top 5 winning teams
- Text report generation

---

### ✅ Task 2 — Web Automation
### Tarefa 2 — Automação Web

- Playwright browser automation
- FIFA Ranking extraction
- Cookie handling
- Top 10 teams extraction
- CSV generation

---

### ✅ Task 3 — SQL Persistence
### Tarefa 3 — Persistência SQL

- PostgreSQL integration
- Dockerized database
- Automatic table creation
- Dataset merge
- UPSERT using PostgreSQL
- Idempotent execution

---

# 📂 Application Flow
## Fluxo da Aplicação

```
API-Football
        │
        ▼
world_cup_matches.json
        │
        ▼
Data Transformation
        │
        ▼
Data Cleaning
        │
        ▼
Match Analysis
        │
        ▼
Text Report
        │
        ▼
FIFA Ranking Scraper
        │
        ▼
CSV
        │
        ▼
Dataset Merge
        │
        ▼
PostgreSQL
```

---

# ⚙️ Installation
## Instalação

Clone the repository

```bash
git clone <https://github.com/thaynabcosta/world-cup-intelligence-hub.git>

cd Desafio-Tecnico-FPF
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Install Playwright browsers

```bash
playwright install
```

---

# 🐳 Running PostgreSQL
## Executando o PostgreSQL

Start container

```bash
docker compose up --build
```

Verify container

```bash
docker compose ps
```

Stop container

```bash
docker compose down
```

---

# ▶️ Running the Project
## Executando o Projeto

Simply execute

```bash
python main.py
```

The application will automatically:

1. Initialize PostgreSQL.
2. Consume API-Football.
3. Generate JSON.
4. Transform data.
5. Clean data.
6. Analyze matches.
7. Generate report.
8. Scrape FIFA Ranking.
9. Generate CSV.
10. Merge datasets.
11. Persist results into PostgreSQL.

---

# 📄 Generated Files
## Arquivos Gerados

```
data/

├── fifa_ranking.csv
└── world_cup_matches.json

reports/

└── world_cup_analysis_report.txt
```

---

# 🗄️ Database
## Banco de Dados

Table

```
team_statistics
```

| Column | Type |
|----------|-------------|
| id | SERIAL |
| team | VARCHAR(100) |
| wins | INTEGER |
| ranking_points | DECIMAL(10,2) |
| updated_at | TIMESTAMP |

---

# 🔄 Idempotency
## Idempotência

The project uses PostgreSQL UPSERT to prevent duplicate records.

O projeto utiliza UPSERT do PostgreSQL para impedir registros duplicados.

```sql
INSERT ...

ON CONFLICT (team)

DO UPDATE
```

This allows the pipeline to be executed multiple times without duplicating information.

---

# 🔐 Environment Variables
## Variáveis de Ambiente

Create a `.env` file.

```env
API_KEY=YOUR_API_KEY

POSTGRES_DB=world_cup_hub
POSTGRES_USER=world_cup_user
POSTGRES_PASSWORD=world_cup_password
POSTGRES_HOST=localhost
POSTGRES_PORT=5433
```

---

# 🧠 Design Decisions
## Decisões de Projeto

During the implementation, the following software engineering practices were adopted:

- Layered architecture.
- Separation of concerns.
- Single Responsibility Principle.
- Modular pipeline.
- Environment variables for credentials.
- Dockerized database.
- Reusable processing functions.
- Idempotent persistence.
- Descriptive commits following Conventional Commits.
- PEP 8 coding style.

---

# 📈 Future Improvements
## Melhorias Futuras

- Logging
- Unit tests
- Integration tests
- CI/CD Pipeline
- Automatic retries
- Dockerized Python application
- Task 4 (LLM Integration)
- Scheduling with Cron or Airflow

---

# 👩‍💻 Author
## Autora

Developed by **Thayná** as part of the **Python Automation Engineer Technical Assessment** for **FPF Tech**.