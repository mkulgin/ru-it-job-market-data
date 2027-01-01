# Russian & CIS IT Job Market Open Dataset (CC BY 4.0)

[![Python Jobs](https://gitjob.ru/api/badge/stack/python.svg)](https://gitjob.ru/jobs/tag-python)
[![Go Jobs](https://gitjob.ru/api/badge/stack/go.svg)](https://gitjob.ru/jobs/tag-go)
[![DevOps Jobs](https://gitjob.ru/api/badge/stack/devops.svg)](https://gitjob.ru/jobs/role-devops)
[![Data / ML Jobs](https://gitjob.ru/api/badge/stack/ml.svg)](https://gitjob.ru/jobs/role-data-ml)

Weekly auto-updated, **100% anonymized** open dataset of direct IT vacancies in Russia & CIS: salary medians (P25 / Median / P75 in RUB), remote work share, and top technical skills.

- **Source & live interactive portal:** [gitjob.ru/open-data](https://gitjob.ru/open-data)
- **Live salary calculator:** [gitjob.ru/salary](https://gitjob.ru/salary)
- **Live IT Market Pulse:** [gitjob.ru/pulse](https://gitjob.ru/pulse)
- **Direct hiring companies:** [gitjob.ru/hiring-now](https://gitjob.ru/hiring-now)
- **License:** [CC BY 4.0](LICENSE) — free for analytics, articles, pet projects, Kaggle notebooks, and research with attribution to `gitjob.ru`.
- **Privacy & compliance:** Aggregated statistics only; zero personal data (152-FZ compliant), direct employers & tech channels only, zero recruiting agencies.

---

## Latest Snapshot (2027-01-01 / `2026-W53`)

| Metric | Value |
| :--- | ---: |
| Active direct vacancies | **1,994** |
| Remote share | **40.6%** (810) |
| Vacancies with public salary | **18.4%** (367) |
| Overall median salary | **200 000 ₽** |

### Salaries & Demand by Role (Top 15)

| Role | Vacancies | Remote | With Salary | P25 | Median | P75 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `backend` | 323 | 48.9% | 72 | 180 000 ₽ | **250 000 ₽** | 380 000 ₽ |
| `analytics` | 257 | 27.6% | 32 | 161 500 ₽ | **200 000 ₽** | 255 000 ₽ |
| `devops` | 190 | 34.2% | 37 | 110 000 ₽ | **237 500 ₽** | 350 000 ₽ |
| `data_ml` | 171 | 39.8% | 25 | 180 000 ₽ | **280 000 ₽** | 368 000 ₽ |
| `qa` | 142 | 47.2% | 26 | 65 000 ₽ | **150 000 ₽** | 200 000 ₽ |
| `security` | 130 | 25.4% | 6 | 130 000 ₽ | **180 000 ₽** | 200 000 ₽ |
| `gamedev` | 106 | 67.9% | 16 | 47 500 ₽ | **100 000 ₽** | 152 000 ₽ |
| `product` | 95 | 41.1% | 15 | 200 000 ₽ | **300 000 ₽** | 475 000 ₽ |
| `fullstack` | 88 | 55.7% | 33 | 138 750 ₽ | **215 000 ₽** | 285 000 ₽ |
| `design` | 68 | 51.5% | 12 | 93 750 ₽ | **150 000 ₽** | 212 750 ₽ |
| `1c` | 67 | 34.3% | 30 | 175 000 ₽ | **225 000 ₽** | 250 000 ₽ |
| `mobile` | 64 | 32.8% | 7 | 128 250 ₽ | **150 000 ₽** | 300 000 ₽ |
| `frontend` | 64 | 56.2% | 8 | 114 000 ₽ | **209 000 ₽** | 230 000 ₽ |
| `management` | 63 | 31.7% | 6 | 225 000 ₽ | **500 000 ₽** | 750 000 ₽ |
| `project` | 52 | 38.5% | 14 | 100 000 ₽ | **130 000 ₽** | 305 000 ₽ |

### Top 15 Skills in Demand

| Skill | Vacancies | Market Share | Median Salary |
| :--- | ---: | ---: | ---: |
| `python` | 368 | 18.5% | **240 000 ₽** |
| `sql` | 282 | 14.1% | **200 000 ₽** |
| `postgresql` | 200 | 10.0% | **250 000 ₽** |
| `ai` | 181 | 9.1% | **200 000 ₽** |
| `linux` | 171 | 8.6% | **180 000 ₽** |
| `kubernetes` | 164 | 8.2% | **350 000 ₽** |
| `qa` | 135 | 6.8% | **150 000 ₽** |
| `llm` | 133 | 6.7% | **300 000 ₽** |
| `remote` | 133 | 6.7% | **250 000 ₽** |
| `docker` | 124 | 6.2% | **240 000 ₽** |
| `backend` | 116 | 5.8% | **240 000 ₽** |
| `java` | 113 | 5.7% | **212 500 ₽** |
| `gamedev` | 112 | 5.6% | **100 000 ₽** |
| `typescript` | 108 | 5.4% | **215 000 ₽** |
| `devops` | 102 | 5.1% | **280 379 ₽** |

---

## Quick Start (Python / pandas)

Load live data directly from [gitjob.ru](https://gitjob.ru/open-data) or from this repository:

```python
import pandas as pd

roles = pd.read_csv("https://gitjob.ru/api/open-data/roles.csv")
skills = pd.read_csv("https://gitjob.ru/api/open-data/skills.csv")

print(roles.sort_values("median_rub", ascending=False).head(10))
```

Or via `curl`:

```bash
curl -s https://gitjob.ru/api/open-data/summary.json | jq '.totals'
```

## Files & Weekly History

- Latest snapshot: [`data/latest/summary.json`](data/latest/summary.json), [`data/latest/roles.csv`](data/latest/roles.csv), [`data/latest/skills.csv`](data/latest/skills.csv)
- Weekly archive: [`2026-W53`](data/history/2026-W53/)

## Public MCP Server (AI Assistants)

Connect Claude, Cursor, or any MCP-compatible client directly to live Russian & CIS IT vacancies:

- Endpoint: `POST https://gitjob.ru/api/mcp` (JSON-RPC 2.0, read-only, rate-limited)
- Docs: [gitjob.ru/llms.txt](https://gitjob.ru/llms.txt)
