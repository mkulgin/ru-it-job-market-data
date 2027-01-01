#!/usr/bin/env python3
"""Fetch weekly anonymized Russian & CIS IT job market open data from gitjob.ru."""

from __future__ import annotations

import datetime as dt
import json
import pathlib
import urllib.request

BASE_URL = "https://gitjob.ru/api/open-data"
ROOT = pathlib.Path(__file__).resolve().parent.parent
LATEST_DIR = ROOT / "data" / "latest"
HISTORY_DIR = ROOT / "data" / "history"


def fetch(name: str) -> bytes:
    req = urllib.request.Request(
        f"{BASE_URL}/{name}",
        headers={"User-Agent": "ru-it-job-market-data-updater/1.0 (+https://github.com/mkulgin/ru-it-job-market-data)"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def fmt_rub(val: int | float | None) -> str:
    if val is None:
        return "—"
    return f"{int(round(val)):,} ₽".replace(",", " ")


def build_readme(summary: dict, week_tag: str) -> str:
    totals = summary.get("totals", {})
    updated_at = summary.get("updated_at", "")[:10]
    roles = summary.get("by_role", [])[:15]
    skills = summary.get("top_skills", [])[:15]

    role_rows = "\n".join(
        f"| `{r['role']}` | {r['count']} | {r['remote_pct']}% | {r['with_salary']} | {fmt_rub(r.get('p25_rub'))} | **{fmt_rub(r.get('median_rub'))}** | {fmt_rub(r.get('p75_rub'))} |"
        for r in roles
    )
    skill_rows = "\n".join(
        f"| `{s['skill']}` | {s['count']} | {s['share_pct']}% | **{fmt_rub(s.get('median_rub'))}** |"
        for s in skills
    )

    history_dirs = sorted(p.name for p in HISTORY_DIR.iterdir() if p.is_dir())
    history_md = ", ".join(f"[`{h}`](data/history/{h}/)" for h in history_dirs[-12:])

    return f"""# Russian & CIS IT Job Market Open Dataset (CC BY 4.0)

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

## Latest Snapshot ({updated_at} / `{week_tag}`)

| Metric | Value |
| :--- | ---: |
| Active direct vacancies | **{totals.get('active_vacancies', 0):,}** |
| Remote share | **{totals.get('remote_pct', 0)}%** ({totals.get('remote_count', 0):,}) |
| Vacancies with public salary | **{totals.get('with_salary_pct', 0)}%** ({totals.get('with_salary', 0):,}) |
| Overall median salary | **{fmt_rub(totals.get('median_salary_rub'))}** |

### Salaries & Demand by Role (Top 15)

| Role | Vacancies | Remote | With Salary | P25 | Median | P75 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
{role_rows}

### Top 15 Skills in Demand

| Skill | Vacancies | Market Share | Median Salary |
| :--- | ---: | ---: | ---: |
{skill_rows}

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
- Weekly archive: {history_md}

## Public MCP Server (AI Assistants)

Connect Claude, Cursor, or any MCP-compatible client directly to live Russian & CIS IT vacancies:

- Endpoint: `POST https://gitjob.ru/api/mcp` (JSON-RPC 2.0, read-only, rate-limited)
- Docs: [gitjob.ru/llms.txt](https://gitjob.ru/llms.txt)
"""


def main() -> None:
    LATEST_DIR.mkdir(parents=True, exist_ok=True)
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)

    summary_bytes = fetch("summary.json")
    roles_bytes = fetch("roles.csv")
    skills_bytes = fetch("skills.csv")

    summary = json.loads(summary_bytes.decode("utf-8"))
    if not summary.get("totals", {}).get("active_vacancies"):
        raise RuntimeError("Unexpected empty summary payload")

    now = dt.datetime.now(dt.timezone.utc)
    iso_year, iso_week, _ = now.isocalendar()
    week_tag = f"{iso_year}-W{iso_week:02d}"
    week_dir = HISTORY_DIR / week_tag
    week_dir.mkdir(parents=True, exist_ok=True)

    for target_dir in (LATEST_DIR, week_dir):
        (target_dir / "summary.json").write_text(
            json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        (target_dir / "roles.csv").write_bytes(roles_bytes)
        (target_dir / "skills.csv").write_bytes(skills_bytes)

    readme = build_readme(summary, week_tag)
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"Updated dataset for {week_tag}: {summary['totals']['active_vacancies']} active vacancies")


if __name__ == "__main__":
    main()
