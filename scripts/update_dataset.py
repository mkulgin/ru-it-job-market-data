#!/usr/bin/env python3
"""Fetch weekly anonymized Russian & CIS IT job market open data from gitjob.ru."""

from __future__ import annotations

import datetime as dt
import html
import json
import pathlib
import urllib.request

BASE_URL = "https://gitjob.ru/api/open-data"
PAGES_URL = "https://mkulgin.github.io/ru-it-job-market-data/"
ROOT = pathlib.Path(__file__).resolve().parent.parent
LATEST_DIR = ROOT / "data" / "latest"
HISTORY_DIR = ROOT / "data" / "history"
DOCS_DIR = ROOT / "docs"


def fetch(name: str) -> bytes:
    req = urllib.request.Request(
        f"{BASE_URL}/{name}",
        headers={"User-Agent": "ru-it-job-market-data-updater/1.1 (+https://github.com/mkulgin/ru-it-job-market-data)"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def fmt_rub(val: int | float | None) -> str:
    if val is None:
        return "-"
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

> **EN** · [Русская версия ↓](#о-датасете-на-русском) · [Hugging Face](https://huggingface.co/datasets/mkulgin/ru-it-job-market-data) · [Kaggle](https://www.kaggle.com/datasets/mkulgin/russian-and-cis-it-job-market-and-salaries-open-data) · [PyPI `gitjob-data`](https://pypi.org/project/gitjob-data/) · [Glama MCP](https://glama.ai/mcp/connectors/ru.gitjob/git-jobru)

[![Python Jobs](https://gitjob.ru/api/badge/stack/python.svg)](https://gitjob.ru/jobs/python)
[![Go Jobs](https://gitjob.ru/api/badge/stack/go.svg)](https://gitjob.ru/jobs/go)
[![DevOps Jobs](https://gitjob.ru/api/badge/stack/devops.svg)](https://gitjob.ru/jobs/devops)
[![Data / ML Jobs](https://gitjob.ru/api/badge/stack/ml.svg)](https://gitjob.ru/jobs/data-ml)

Weekly auto-updated, **100% anonymized** open dataset of direct IT vacancies in Russia & CIS: salary medians (P25 / Median / P75 in RUB), remote work share, and top technical skills.

- **Interactive web dashboard:** [mkulgin.github.io/ru-it-job-market-data]({PAGES_URL})
- **Source & live interactive portal:** [gitjob.ru/open-data](https://gitjob.ru/open-data)
- **Live salary calculator:** [gitjob.ru/salary](https://gitjob.ru/salary)
- **Live IT Market Pulse:** [gitjob.ru/pulse](https://gitjob.ru/pulse)
- **Direct hiring companies:** [gitjob.ru/hiring-now](https://gitjob.ru/hiring-now)
- **Copyright & License:** Database protected under Russian Civil Code Part IV (Arts. 1260, 1333–1336; author: **Maxim Kulgin**). Aggregated open-data slices are licensed under [CC BY 4.0](LICENSE); free for non-commercial projects, research, and articles with a mandatory explicit active hyperlink to the author and [gitjob.ru/open-data](https://gitjob.ru/open-data). Commercial bulk scraping of the vacancy database is prohibited ([legal terms](https://gitjob.ru/about)).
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

```python
import pandas as pd

roles = pd.read_csv("https://gitjob.ru/api/open-data/roles.csv")
skills = pd.read_csv("https://gitjob.ru/api/open-data/skills.csv")

print(roles.sort_values("median_rub", ascending=False).head(10))
```

## Files & Weekly History

- Latest snapshot: [`data/latest/summary.json`](data/latest/summary.json), [`data/latest/roles.csv`](data/latest/roles.csv), [`data/latest/skills.csv`](data/latest/skills.csv)
- Weekly archive: {history_md}

## Public MCP Server (AI Assistants)

- Endpoint: `POST https://gitjob.ru/api/mcp` (JSON-RPC 2.0, read-only, rate-limited)
- Docs: [gitjob.ru/llms.txt](https://gitjob.ru/llms.txt)
- Glama Connector: [glama.ai/mcp/connectors/ru.gitjob/git-jobru](https://glama.ai/mcp/connectors/ru.gitjob/git-jobru)

---

## О датасете (на русском)

Еженедельно обновляемый **открытый датасет IT-рынка и зарплат в России и СНГ** (CSV и JSON, лицензия **CC BY 4.0**, строго **0 персональных данных**, соответствует 152-ФЗ). Данные собираются только по прямым IT-вакансиям без кадровых агентств на проекте **[gitjob.ru](https://gitjob.ru/open-data)**.

- **Текущий срез ({updated_at}):** **{totals.get('active_vacancies', 0):,}** активных прямых вакансий · доля удалёнки **{totals.get('remote_pct', 0)}%** · вилка указана в **{totals.get('with_salary_pct', 0)}%** · общая медиана зарплат **{fmt_rub(totals.get('median_salary_rub'))}**.
- **Портал открытых данных и SVG-бейджи:** [gitjob.ru/open-data](https://gitjob.ru/open-data)
- **Калькулятор IT-зарплат:** [gitjob.ru/salary](https://gitjob.ru/salary) · **Пульс рынка:** [gitjob.ru/pulse](https://gitjob.ru/pulse) · **Компании, которые нанимают:** [gitjob.ru/hiring-now](https://gitjob.ru/hiring-now)
- **Python-клиент и CLI:** `pip install gitjob-data` ([PyPI](https://pypi.org/project/gitjob-data/))
- **Зеркала датасета:** [Hugging Face](https://huggingface.co/datasets/mkulgin/ru-it-job-market-data) · [Kaggle](https://www.kaggle.com/datasets/mkulgin/russian-and-cis-it-job-market-and-salaries-open-data)
- **Публичный MCP-сервер для AI-ассистентов:** `POST https://gitjob.ru/api/mcp` ([спецификация](https://gitjob.ru/llms.txt))

**Авторское и смежное право РФ:** структурированная база данных и аналитические срезы **gitjob.ru** охраняются законодательством РФ (ст. 1260, ст. 1333–1336 ГК РФ; автор — **Максим Кульгин**). Для некоммерческих проектов, исследований, дипломов, блогов и пет-проектов использование свободно (агрегированные срезы — по лицензии **CC BY 4.0**) при обязательном указании автора и явной активной гиперссылки на проект: [Максим Кульгин / gitjob.ru](https://gitjob.ru/open-data). Коммерческое массовое копирование базы вакансий без согласия автора запрещено ([правовая информация](https://gitjob.ru/about)).
"""


def build_html(summary: dict, week_tag: str) -> str:
    totals = summary.get("totals", {})
    updated_at = summary.get("updated_at", "")[:10]
    roles = summary.get("by_role", [])[:15]
    skills = summary.get("top_skills", [])[:15]
    max_med = max((r.get("median_rub") or 0 for r in roles), default=1) or 1

    role_rows_html = "\n".join(
        f"""<tr>
          <td><code>{html.escape(str(r['role']))}</code></td>
          <td class="num">{r['count']}</td>
          <td class="num">{r['remote_pct']}%</td>
          <td class="num">{fmt_rub(r.get('p25_rub'))}</td>
          <td class="num"><strong>{fmt_rub(r.get('median_rub'))}</strong>
            <div class="bar"><span style="width:{min(100, int(((r.get('median_rub') or 0) / max_med) * 100))}%"></span></div>
          </td>
          <td class="num">{fmt_rub(r.get('p75_rub'))}</td>
        </tr>"""
        for r in roles
    )

    skill_rows_html = "\n".join(
        f"""<tr>
          <td><code>{html.escape(str(s['skill']))}</code></td>
          <td class="num">{s['count']}</td>
          <td class="num">{s['share_pct']}%</td>
          <td class="num"><strong>{fmt_rub(s.get('median_rub'))}</strong></td>
        </tr>"""
        for s in skills
    )

    json_ld = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "Dataset",
            "name": "Russian & CIS IT Job Market Open Dataset",
            "description": "Weekly auto-updated anonymized dataset of direct IT vacancies, median salaries (P25/Median/P75 in RUB), remote work share, and top skills in Russia & CIS.",
            "url": PAGES_URL,
            "isBasedOn": "https://gitjob.ru/open-data",
            "license": "https://creativecommons.org/licenses/by/4.0/",
            "creator": {"@type": "Person", "name": "Maxim Kulgin", "url": "https://mkulgin.github.io/"},
            "dateModified": updated_at,
            "distribution": [
                {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": "https://gitjob.ru/api/open-data/roles.csv"},
                {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": "https://gitjob.ru/api/open-data/skills.csv"},
                {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": "https://gitjob.ru/api/open-data/summary.json"},
            ],
        },
        ensure_ascii=False,
    )

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Russian &amp; CIS IT Job Market Open Dataset (CC BY 4.0) | gitjob.ru</title>
  <meta name="description" content="Weekly auto-updated anonymized dataset of Russian and CIS IT salaries by role, remote share, and skills in demand. Powered by gitjob.ru.">
  <link rel="canonical" href="{PAGES_URL}">
  <script type="application/ld+json">{json_ld}</script>
  <style>
    :root {{ color-scheme: light dark; --bg: #ffffff; --fg: #111827; --muted: #6b7280; --card: #f9fafb; --border: #e5e7eb; --accent: #2563eb; }}
    @media (prefers-color-scheme: dark) {{ :root {{ --bg: #0b0f19; --fg: #f3f4f6; --muted: #9ca3af; --card: #111827; --border: #1f2937; --accent: #60a5fa; }} }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: var(--bg); color: var(--fg); line-height: 1.6; }}
    .wrap {{ max-width: 980px; margin: 0 auto; padding: 28px 18px 56px; }}
    h1 {{ font-size: 1.9rem; margin: 0 0 8px; line-height: 1.25; }}
    h2 {{ font-size: 1.25rem; margin: 32px 0 12px; }}
    p.lead {{ color: var(--muted); margin: 0 0 20px; }}
    a {{ color: var(--accent); text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    .badges {{ display: flex; flex-wrap: wrap; gap: 8px; margin: 14px 0 22px; }}
    .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 12px; margin: 18px 0 24px; }}
    .kpi {{ background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 14px 16px; }}
    .kpi .label {{ font-size: 0.82rem; color: var(--muted); }}
    .kpi .val {{ font-size: 1.45rem; font-weight: 700; margin-top: 4px; }}
    .links {{ display: flex; flex-wrap: wrap; gap: 10px; margin: 16px 0 24px; }}
    .btn {{ display: inline-block; padding: 8px 14px; border-radius: 8px; border: 1px solid var(--border); background: var(--card); font-size: 0.9rem; font-weight: 500; }}
    .btn.primary {{ background: var(--accent); color: #fff; border-color: var(--accent); }}
    .table-wrap {{ overflow-x: auto; border: 1px solid var(--border); border-radius: 10px; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.92rem; }}
    th, td {{ padding: 10px 12px; border-bottom: 1px solid var(--border); text-align: left; }}
    th {{ background: var(--card); font-weight: 600; }}
    td.num, th.num {{ text-align: right; white-space: nowrap; }}
    .bar {{ height: 5px; background: var(--border); border-radius: 99px; margin-top: 4px; min-width: 80px; }}
    .bar span {{ display: block; height: 100%; background: var(--accent); border-radius: 99px; }}
    pre {{ background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 14px; overflow-x: auto; font-size: 0.88rem; }}
    footer {{ margin-top: 40px; padding-top: 16px; border-top: 1px solid var(--border); color: var(--muted); font-size: 0.86rem; }}
  </style>
</head>
<body>
  <main class="wrap">
    <h1>Russian &amp; CIS IT Job Market Open Dataset</h1>
    <p class="lead">Weekly auto-updated, 100% anonymized salary &amp; skills statistics from direct IT employers (CC BY 4.0, zero personal data). Snapshot: <strong>{updated_at}</strong> (<code>{week_tag}</code>) &middot; <a href="#ru">Русская версия &darr;</a></p>

    <div class="badges">
      <a href="https://gitjob.ru/jobs/python"><img src="https://gitjob.ru/api/badge/stack/python.svg" alt="Python IT jobs"></a>
      <a href="https://gitjob.ru/jobs/go"><img src="https://gitjob.ru/api/badge/stack/go.svg" alt="Go IT jobs"></a>
      <a href="https://gitjob.ru/jobs/devops"><img src="https://gitjob.ru/api/badge/stack/devops.svg" alt="DevOps IT jobs"></a>
      <a href="https://gitjob.ru/jobs/data-ml"><img src="https://gitjob.ru/api/badge/stack/ml.svg" alt="Data ML IT jobs"></a>
    </div>

    <div class="links">
      <a class="btn primary" href="https://gitjob.ru/open-data">Live Open Data Portal on gitjob.ru</a>
      <a class="btn" href="https://gitjob.ru/salary">Salary Calculator</a>
      <a class="btn" href="https://gitjob.ru/pulse">IT Market Pulse</a>
      <a class="btn" href="https://gitjob.ru/hiring-now">Hiring Companies</a>
      <a class="btn" href="https://github.com/mkulgin/ru-it-job-market-data">GitHub Archive (CSV/JSON)</a>
    </div>

    <section class="kpis">
      <div class="kpi"><div class="label">Active direct vacancies</div><div class="val">{totals.get('active_vacancies', 0):,}</div></div>
      <div class="kpi"><div class="label">Remote share</div><div class="val">{totals.get('remote_pct', 0)}%</div></div>
      <div class="kpi"><div class="label">With public salary</div><div class="val">{totals.get('with_salary_pct', 0)}%</div></div>
      <div class="kpi"><div class="label">Overall median salary</div><div class="val">{fmt_rub(totals.get('median_salary_rub'))}</div></div>
    </section>

    <h2>Salaries &amp; Demand by Role (Top 15)</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Role</th><th class="num">Vacancies</th><th class="num">Remote</th><th class="num">P25</th><th class="num">Median</th><th class="num">P75</th></tr></thead>
        <tbody>{role_rows_html}</tbody>
      </table>
    </div>

    <h2>Top 15 Technical Skills</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Skill</th><th class="num">Vacancies</th><th class="num">Share</th><th class="num">Median Salary</th></tr></thead>
        <tbody>{skill_rows_html}</tbody>
      </table>
    </div>

    <h2>Use in Python / pandas</h2>
    <pre><code>import pandas as pd

roles = pd.read_csv("https://gitjob.ru/api/open-data/roles.csv")
skills = pd.read_csv("https://gitjob.ru/api/open-data/skills.csv")
print(roles.sort_values("median_rub", ascending=False).head(10))</code></pre>

    <section id="ru" lang="ru" style="margin-top:2.5rem;padding-top:1.5rem;border-top:1px solid #e7e1d6">
      <h2>Открытые данные IT-рынка и зарплат РФ и СНГ (CC BY 4.0)</h2>
      <p>Еженедельно обновляемый обезличенный датасет прямых IT-вакансий без агентств (0 ПДн, 152-ФЗ). База данных охраняется авторским и смежным правом РФ (ст. 1260, 1333–1336 ГК РФ; автор: Максим Кульгин). Свободно для некоммерческих проектов и публикаций с обязательной активной гиперссылкой на <a href="https://gitjob.ru/open-data">gitjob.ru</a>. Текущий срез ({updated_at}): <strong>{totals.get('active_vacancies', 0):,}</strong> вакансий, доля удалёнки <strong>{totals.get('remote_pct', 0)}%</strong>, медиана зарплат <strong>{fmt_rub(totals.get('median_salary_rub'))}</strong>.</p>
      <p>
        <a href="https://gitjob.ru/open-data">Портал открытых данных gitjob.ru</a> &middot;
        <a href="https://pypi.org/project/gitjob-data/">PyPI gitjob-data</a> &middot;
        <a href="https://huggingface.co/datasets/mkulgin/ru-it-job-market-data">Hugging Face</a> &middot;
        <a href="https://www.kaggle.com/datasets/mkulgin/russian-and-cis-it-job-market-and-salaries-open-data">Kaggle</a> &middot;
        <a href="https://glama.ai/mcp/connectors/ru.gitjob/git-jobru">Glama MCP</a>
      </p>
    </section>

    <footer>
      Data source: <a href="https://gitjob.ru/open-data">gitjob.ru/open-data</a> (CC BY 4.0) &middot;
      Public MCP Server: <a href="https://gitjob.ru/llms.txt">gitjob.ru/llms.txt</a> &middot;
      Maintained by <a href="https://mkulgin.github.io/">Maxim Kulgin</a>.
    </footer>
  </main>
</body>
</html>
"""


def main() -> None:
    LATEST_DIR.mkdir(parents=True, exist_ok=True)
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)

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

    (ROOT / "README.md").write_text(build_readme(summary, week_tag), encoding="utf-8")
    (DOCS_DIR / "index.html").write_text(build_html(summary, week_tag), encoding="utf-8")
    (DOCS_DIR / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {PAGES_URL}sitemap.xml\n", encoding="utf-8"
    )
    updated_at = summary.get("updated_at", "")[:10]
    (DOCS_DIR / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{PAGES_URL}</loc><lastmod>{updated_at}</lastmod><changefreq>weekly</changefreq></url>\n</urlset>\n',
        encoding="utf-8",
    )
    print(f"Updated dataset + GitHub Pages for {week_tag}: {summary['totals']['active_vacancies']} active vacancies")


if __name__ == "__main__":
    main()
