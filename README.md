# Russian & CIS IT Job Market Open Dataset (CC BY 4.0)

> **EN** · [Русская версия ↓](#о-датасете-на-русском) · [Hugging Face](https://huggingface.co/datasets/mkulgin/ru-it-job-market-data) · [Kaggle](https://www.kaggle.com/datasets/mkulgin/russian-and-cis-it-job-market-and-salaries-open-data) · [PyPI `gitjob-data`](https://pypi.org/project/gitjob-data/) · [Glama MCP](https://glama.ai/mcp/connectors/ru.gitjob/git-jobru)

[![Python Jobs](https://gitjob.ru/api/badge/stack/python.svg)](https://gitjob.ru/jobs/python)
[![Go Jobs](https://gitjob.ru/api/badge/stack/go.svg)](https://gitjob.ru/jobs/go)
[![DevOps Jobs](https://gitjob.ru/api/badge/stack/devops.svg)](https://gitjob.ru/jobs/devops)
[![Data / ML Jobs](https://gitjob.ru/api/badge/stack/ml.svg)](https://gitjob.ru/jobs/data-ml)

Weekly auto-updated, **100% anonymized** open dataset of direct IT vacancies in Russia & CIS: salary medians (P25 / Median / P75 in RUB), remote work share, and top technical skills.

- **Interactive web dashboard:** [mkulgin.github.io/ru-it-job-market-data](https://mkulgin.github.io/ru-it-job-market-data/)
- **Source & live interactive portal:** [gitjob.ru/open-data](https://gitjob.ru/open-data)
- **Live salary calculator:** [gitjob.ru/salary](https://gitjob.ru/salary)
- **Live IT Market Pulse:** [gitjob.ru/pulse](https://gitjob.ru/pulse)
- **Direct hiring companies:** [gitjob.ru/hiring-now](https://gitjob.ru/hiring-now)
- **Copyright & License:** Database protected under Russian Civil Code Part IV (Arts. 1260, 1333–1336; author: **Maxim Kulgin**). Aggregated open-data slices are licensed under [CC BY 4.0](LICENSE); free for non-commercial projects, research, and articles with a mandatory explicit active hyperlink to the author and [gitjob.ru/open-data](https://gitjob.ru/open-data). Commercial bulk scraping of the vacancy database is prohibited ([legal terms](https://gitjob.ru/about)).
- **Privacy & compliance:** Aggregated statistics only; zero personal data (152-FZ compliant), direct employers & tech channels only, zero recruiting agencies.

---

## Latest Snapshot (2027-01-01 / `2026-W53`)

| Metric | Value |
| :--- | ---: |
| Active direct vacancies | **1,985** |
| Remote share | **40.5%** (803) |
| Vacancies with public salary | **18.3%** (364) |
| Overall median salary | **200 000 ₽** |

### Salaries & Demand by Role (Top 15)

| Role | Vacancies | Remote | With Salary | P25 | Median | P75 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `backend` | 323 | 49.2% | 72 | 180 000 ₽ | **250 000 ₽** | 380 000 ₽ |
| `analytics` | 256 | 27.3% | 31 | 140 000 ₽ | **180 000 ₽** | 255 000 ₽ |
| `devops` | 189 | 33.9% | 37 | 110 000 ₽ | **237 500 ₽** | 350 000 ₽ |
| `data_ml` | 169 | 39.1% | 23 | 180 000 ₽ | **280 000 ₽** | 368 000 ₽ |
| `qa` | 141 | 47.5% | 26 | 65 000 ₽ | **150 000 ₽** | 200 000 ₽ |
| `security` | 129 | 24.8% | 6 | 130 000 ₽ | **180 000 ₽** | 200 000 ₽ |
| `gamedev` | 106 | 67.9% | 16 | 47 500 ₽ | **100 000 ₽** | 152 000 ₽ |
| `product` | 93 | 40.9% | 14 | 185 000 ₽ | **300 000 ₽** | 475 000 ₽ |
| `fullstack` | 88 | 55.7% | 33 | 138 750 ₽ | **215 000 ₽** | 285 000 ₽ |
| `design` | 68 | 51.5% | 12 | 93 750 ₽ | **150 000 ₽** | 212 750 ₽ |
| `1c` | 67 | 34.3% | 30 | 175 000 ₽ | **225 000 ₽** | 250 000 ₽ |
| `frontend` | 65 | 55.4% | 9 | 114 000 ₽ | **206 000 ₽** | 220 000 ₽ |
| `mobile` | 64 | 32.8% | 7 | 128 250 ₽ | **150 000 ₽** | 300 000 ₽ |
| `management` | 63 | 31.7% | 6 | 225 000 ₽ | **500 000 ₽** | 750 000 ₽ |
| `project` | 51 | 37.3% | 14 | 100 000 ₽ | **130 000 ₽** | 305 000 ₽ |

### Top 15 Skills in Demand

| Skill | Vacancies | Market Share | Median Salary |
| :--- | ---: | ---: | ---: |
| `python` | 368 | 18.5% | **240 000 ₽** |
| `sql` | 282 | 14.2% | **200 000 ₽** |
| `postgresql` | 200 | 10.1% | **250 000 ₽** |
| `ai` | 180 | 9.1% | **185 000 ₽** |
| `linux` | 171 | 8.6% | **180 000 ₽** |
| `kubernetes` | 164 | 8.3% | **350 000 ₽** |
| `qa` | 134 | 6.8% | **150 000 ₽** |
| `remote` | 133 | 6.7% | **250 000 ₽** |
| `llm` | 131 | 6.6% | **300 000 ₽** |
| `docker` | 124 | 6.2% | **240 000 ₽** |
| `backend` | 115 | 5.8% | **240 000 ₽** |
| `java` | 113 | 5.7% | **212 500 ₽** |
| `gamedev` | 112 | 5.6% | **100 000 ₽** |
| `typescript` | 107 | 5.4% | **215 000 ₽** |
| `kafka` | 102 | 5.1% | **255 000 ₽** |

---

## Quick Start (Python / pandas)

```python
import pandas as pd

roles = pd.read_csv("https://gitjob.ru/api/open-data/roles.csv")
skills = pd.read_csv("https://gitjob.ru/api/open-data/skills.csv")

print(roles.sort_values("median_rub", ascending=False).head(10))
```

## Files & Weekly History

- Latest snapshot: [`data/latest/summary.json`](data/latest/summary.json), [`data/latest/roles.csv`](data/latest/roles.csv), [`data/latest/skills.csv`](data/latest/skills.csv)
- Weekly archive: [`2026-W53`](data/history/2026-W53/)

## Public MCP Server (AI Assistants)

- Endpoint: `POST https://gitjob.ru/api/mcp` (JSON-RPC 2.0, read-only, rate-limited)
- Docs: [gitjob.ru/llms.txt](https://gitjob.ru/llms.txt)
- Glama Connector: [glama.ai/mcp/connectors/ru.gitjob/git-jobru](https://glama.ai/mcp/connectors/ru.gitjob/git-jobru)

---

## О датасете (на русском)

Еженедельно обновляемый **открытый датасет IT-рынка и зарплат в России и СНГ** (CSV и JSON, лицензия **CC BY 4.0**, строго **0 персональных данных**, соответствует 152-ФЗ). Данные собираются только по прямым IT-вакансиям без кадровых агентств на проекте **[gitjob.ru](https://gitjob.ru/open-data)**.

- **Текущий срез (2027-01-01):** **1,985** активных прямых вакансий · доля удалёнки **40.5%** · вилка указана в **18.3%** · общая медиана зарплат **200 000 ₽**.
- **Портал открытых данных и SVG-бейджи:** [gitjob.ru/open-data](https://gitjob.ru/open-data)
- **Калькулятор IT-зарплат:** [gitjob.ru/salary](https://gitjob.ru/salary) · **Пульс рынка:** [gitjob.ru/pulse](https://gitjob.ru/pulse) · **Компании, которые нанимают:** [gitjob.ru/hiring-now](https://gitjob.ru/hiring-now)
- **Python-клиент и CLI:** `pip install gitjob-data` ([PyPI](https://pypi.org/project/gitjob-data/))
- **Зеркала датасета:** [Hugging Face](https://huggingface.co/datasets/mkulgin/ru-it-job-market-data) · [Kaggle](https://www.kaggle.com/datasets/mkulgin/russian-and-cis-it-job-market-and-salaries-open-data)
- **Публичный MCP-сервер для AI-ассистентов:** `POST https://gitjob.ru/api/mcp` ([спецификация](https://gitjob.ru/llms.txt))

**Авторское и смежное право РФ:** структурированная база данных и аналитические срезы **gitjob.ru** охраняются законодательством РФ (ст. 1260, ст. 1333–1336 ГК РФ; автор — **Максим Кульгин**). Для некоммерческих проектов, исследований, дипломов, блогов и пет-проектов использование свободно (агрегированные срезы — по лицензии **CC BY 4.0**) при обязательном указании автора и явной активной гиперссылки на проект: [Максим Кульгин / gitjob.ru](https://gitjob.ru/open-data). Коммерческое массовое копирование базы вакансий без согласия автора запрещено ([правовая информация](https://gitjob.ru/about)).
