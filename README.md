# AutoReport — Automated Report & Analytics Generator

AutoReport is a Python 3.11+ CLI application for ingesting business data, performing statistical/trend/anomaly analysis, generating charts, and producing professional HTML/PDF reports from YAML templates.

## Features

- CSV, Excel, JSON, SQLite and REST API ingestion
- Summary statistics and group-by analysis
- Correlations
- Moving averages and growth rates
- Lightweight seasonality analysis
- Z-score and IQR anomaly detection
- Bar, line, pie, scatter, heatmap and histogram charts
- Interactive Plotly HTML charts
- Jinja2 HTML reports
- ReportLab PDF reports
- YAML-configurable templates
- APScheduler recurring jobs
- Typer CLI
- pytest test suite

## Quick Start

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1

pip install -e .
autoreport list-templates
autoreport validate templates/sales.yaml
autoreport generate --source data/sales.csv --template templates/sales.yaml --format both
```

Reports are written under `reports/`.

## Architecture

CLI -> DataSource adapters -> Analysis Engine -> Chart Factory -> Report Builders.

The ingestion layer uses an Adapter-style interface, charts use a factory, and YAML controls report configuration.

## Tests

```bash
pip install -e ".[dev]"
pytest
pytest --cov=autoreport --cov-report=term-missing
```

## Demo

Use `templates/sales.yaml` with `data/sales.csv`, generate both formats, open the HTML report in a browser, and show the PDF output. Then demonstrate validation, template listing and scheduler commands.

## Internship deliverables

This repository includes:
- installable package
- clean source tree
- Sales, HR and Inventory templates
- sample datasets
- report generation
- tests
- user/template guides
- CLI demo workflow
