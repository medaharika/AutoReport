# 5-Minute Demo Script

1. `autoreport --help` — show the CLI.
2. `autoreport list-templates` — show Sales, HR, Inventory.
3. `autoreport validate templates/sales.yaml` — show configuration validation.
4. `autoreport generate --source data/sales.csv --template templates/sales.yaml --format both`
5. Open `reports/html/sales_report.html` and show interactive charts, statistics and anomaly summary.
6. Open `reports/pdf/sales_report.pdf`.
7. Explain the Adapter, Analysis Engine and Chart Factory architecture.
8. Show `pytest` and briefly explain the test suite.
9. Mention APScheduler for recurring generation.
