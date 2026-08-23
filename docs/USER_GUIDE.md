# AutoReport User Guide

## Installation

Create a Python 3.11+ environment and run:

```bash
pip install -e .
```

## Generate reports

```bash
autoreport generate --source data/sales.csv --template templates/sales.yaml --format both
```

Formats are `html`, `pdf`, or `both`.

## Validate templates

```bash
autoreport validate templates/sales.yaml
```

## List templates

```bash
autoreport list-templates
```

## Schedule

Every 60 minutes:

```bash
autoreport schedule --source data/sales.csv --template templates/sales.yaml --interval 60
```

Daily at 9 AM:

```bash
autoreport schedule --source data/sales.csv --template templates/sales.yaml --daily-hour 9
```

## SQLite

```bash
autoreport generate --source data/sample.db --source-type sqlite --query "SELECT * FROM sales" --template templates/sales.yaml --format html
```
