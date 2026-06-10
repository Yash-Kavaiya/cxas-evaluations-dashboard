# CX Agent Studio — Evaluations Dashboard

A production-ready, Google Cloud-inspired dark-mode dashboard for exploring and monitoring **CX Agent Studio** (and Vertex AI Agent Builder) evaluation resources.

Built as a self-contained Flask demo with realistic mock data covering the full evaluation lifecycle:

- evaluationDatasets
- evaluations
- evaluationRuns
- evaluationExpectations
- evaluations.results
- scheduledEvaluationRuns

## Features

- **Overview Dashboard**: Key metrics, pass rate trends, type distribution
- **Datasets**: Golden & scenario evaluation datasets
- **Evaluations**: GOLDEN vs SCENARIO runs with pass rates
- **Evaluation Runs**: Live status (COMPLETED / RUNNING / FAILED / QUEUED) with progress
- **Results**: Per-run outcome, semantic similarity, hallucination detection, tool calls, latency
- **Expectations**: LLM criteria and tool expectations
- **Scheduled Runs**: Cron-style schedules with enable/disable
- **Full API Reference**: All v1beta resource methods documented in UI

## Tech Stack

- Backend: Flask 3.0
- Frontend: Vanilla JS + Google Sans / DM Sans typography + Material Symbols
- Design: Google Cloud dark theme (#0d1117 base)
- No external dependencies beyond Flask

## Quick Start

```bash
# 1. Clone
git clone https://github.com/Yash-Kavaiya/cxas-evaluations-dashboard.git
cd cxas-evaluations-dashboard

# 2. Create virtualenv & install
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 3. Run
python app.py
```

Open http://localhost:5000

All data is mocked in-memory and regenerates on restart (perfect for demos & prototyping).

## Screenshots (Playwright E2E Tested)

All screenshots captured using **Playwright CLI** (Chromium, 2x resolution) against the live running Flask app.

### 1. Full Dashboard Overview
![Dashboard Overview](screenshots/01-dashboard-overview.png)

### 2. Key Metrics Section
![Metrics Section](screenshots/02-metrics-section.png)

### 3. Recent Evaluation Runs Table
![Recent Runs](screenshots/03-recent-runs.png)

### 4. Datasets View
![Datasets View](screenshots/04-datasets-view.png)

## Project Structure

```
cxas-evaluations-dashboard/
├── app.py                 # Flask backend + mock data generators
├── requirements.txt
├── .gitignore
├── README.md
├── templates/
│   └── index.html         # Complete self-contained dashboard (CSS + JS)
└── static/                # (reserved for future assets)
```

## API Endpoints

| Endpoint              | Description                     |
|-----------------------|---------------------------------|
| GET /                 | Dashboard UI                    |
| GET /api/stats        | Aggregate metrics + trends      |
| GET /api/datasets     | Evaluation datasets             |
| GET /api/evaluations  | All evaluations                 |
| GET /api/runs         | Evaluation runs                 |
| GET /api/results?run= | Results for a specific run      |
| GET /api/expectations | Evaluation expectations         |
| GET /api/scheduled    | Scheduled evaluation runs       |
| GET /api/reference    | Complete OpenAPI-style reference|

## Mock Data Highlights

- 6 realistic datasets (service center, appointment booking, parts ordering, etc.)
- 12 evaluations (mix of GOLDEN / SCENARIO)
- 18 evaluation runs with realistic state distribution
- 30+ results with latency, similarity, hallucination flags
- 8 expectations (LLM criteria + tool expectations)
- 4 scheduled nightly/regression suites

## Use Cases

- Internal demo for CX Agent Studio evaluation features
- UI prototype before connecting to real Vertex AI / Dialogflow CX APIs
- Training material for "30 Days of CX Agent Studio" series
- Quick reference for all evaluation resource methods

## Author

**Yash Kavaiya** — Senior Conversational AI Engineer  
@genai_guru | Ex-EXL, Accenture, TCS/Google BU | IIT Madras Data Science

Part of the CX Agent Studio educational content series.

## License

MIT — feel free to use in your own CX/Agent projects.

## Contributing

PRs welcome! Especially around:
- Real API integration (Vertex AI Evaluation Service)
- Additional visualization (charts via Chart.js)
- Export to CSV / BigQuery

---

**Status**: Complete & validated (June 2026)  
**Folder**: Properly organized as `cxas-evaluations-dashboard` (was previously scattered in Downloads/files)
