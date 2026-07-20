# 🎧 France Top 50 — Content Compliance & Format Preference Analysis

**Client:** Atlantic Recording Corporation × Unified Mentor
**Author:** Prekshitha

Audience sensitivity, content compliance, and release-format analysis of the France
Top 50 Spotify chart (18 May 2024 – 27 Nov 2025), built to guide Atlantic's
France-specific release strategy.

## 📊 Project Overview

Atlantic has daily France Top 50 chart data but lacked clarity on:
- How explicit content performs relative to clean tracks
- Whether French charts prefer singles or album tracks
- How song duration aligns with listener acceptance
- Whether larger albums dilute or strengthen individual track performance

This project answers those questions with a full data pipeline, a research paper,
an executive summary, and a live interactive dashboard.

## 🗂️ Project Structure

```
├── data/
│   ├── raw_data.csv              # Original dataset
│   ├── cleaned_data.csv          # Cleaned & feature-engineered dataset
│   └── kpi_results.json          # All computed KPIs
├── charts/                       # 10 static charts used in the research paper
├── app/
│   └── streamlit_app.py          # Interactive Streamlit dashboard
├── 01_clean_data.py               # Step 1: data validation & preparation
├── 02_eda_kpis.py                 # Step 2-6: EDA + KPI computation
├── 03_generate_charts.py          # Chart generation
├── generate_paper.js              # Builds the Word research paper
├── generate_exec_summary.js       # Builds the Word executive summary
├── Research_Paper_France_Top50_Analysis.docx
├── Executive_Summary_France_Top50.docx
└── README.md
```

## 🚀 How to Run

### 1. Set up the environment
```bash
pip install pandas matplotlib streamlit plotly
```

### 2. Reproduce the analysis (optional — outputs are already included)
```bash
python 01_clean_data.py
python 02_eda_kpis.py
python 03_generate_charts.py
```

### 3. Run the dashboard
```bash
cd app
streamlit run streamlit_app.py
```
Then open the URL Streamlit prints (usually `http://localhost:8501`).

## 📈 Key Findings

| KPI | Value | Insight |
|---|---|---|
| Explicit Content Share | 56.3% | Majority of chart entries are explicit — not a minority category |
| Clean vs Explicit Popularity | 80.9 vs 73.3 | Clean tracks sustain higher average popularity |
| Single vs Album Share | 47.1% vs 52.9% | Near-balanced, but singles score higher on popularity |
| Album Size Impact Index | 0.85 | Large albums (20+ tracks) dilute individual track popularity ~15% |
| Average Song Duration | 3.09 min | Matches global streaming-era norm, not a distinct French preference |

Full analysis, charts, and recommendations are in
`Research_Paper_France_Top50_Analysis.docx`.

## 🖥️ Dashboard Features

- **Date range selector** — filter any period in the 18-month dataset
- **Rank tier filter** — Top 10 / Top 25 / Top 50
- **Explicit content toggle** — All / Explicit only / Clean only
- **Album type filter** — Single / Album
- 4 tabs: Explicit vs Clean, Format Analysis, Duration Analysis, Compliance Summary
- Live KPI cards, interactive Plotly charts, and a filtered raw-data explorer

## 🧰 Tech Stack

- **Python** (pandas, matplotlib) — data cleaning & static analysis
- **Streamlit + Plotly** — interactive dashboard
- **Node.js (docx)** — Word document generation (research paper & executive summary)

## 📄 Deliverables

1. ✅ Research paper (EDA, insights, recommendations) — `.docx`
2. ✅ Streamlit dashboard (live analytics)
3. ✅ Executive summary for government stakeholders — `.docx`
