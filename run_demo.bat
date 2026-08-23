@echo off
python -m venv .venv
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -e .
python scripts\generate_sample_data.py
autoreport list-templates
autoreport validate templates\sales.yaml
autoreport generate --source data\sales.csv --template templates\sales.yaml --format both
pytest
pause
