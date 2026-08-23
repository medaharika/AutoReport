from pathlib import Path
import typer
from .config import load_template, ConfigError
from .pipeline import generate_report
from .scheduling.scheduler import run_schedule

app = typer.Typer(help="AutoReport — Automated Report & Analytics Generator")

@app.command()
def generate(
    source: str = typer.Option(..., help="CSV/Excel/JSON/SQLite path or API URL"),
    template: str = typer.Option(..., help="YAML report template"),
    format: str = typer.Option("both", help="html, pdf, or both"),
    output: str = typer.Option("reports", help="Output directory"),
    source_type: str = typer.Option(None, help="Optional: csv, excel, json, sqlite, api"),
    query: str = typer.Option(None, help="SQL query for SQLite sources"),
):
    """Generate a report from a data source and YAML template."""
    if format not in {"html","pdf","both"}:
        raise typer.BadParameter("format must be html, pdf, or both")
    try:
        results = generate_report(source, template, format, output, source_type, query)
        for kind, path in results.items():
            typer.echo(f"{kind.upper()} report: {path}")
    except Exception as exc:
        typer.echo(f"Error: {exc}", err=True)
        raise typer.Exit(1)

@app.command()
def validate(template: str = typer.Argument(...)):
    """Validate a YAML report template."""
    try:
        load_template(template)
        typer.echo(f"Valid template: {template}")
    except ConfigError as exc:
        typer.echo(f"Invalid template: {exc}", err=True)
        raise typer.Exit(1)

@app.command(name="list-templates")
def list_templates(directory: str = typer.Option("templates")):
    """List available YAML templates."""
    paths = sorted(Path(directory).glob("*.yaml"))
    if not paths:
        typer.echo("No templates found.")
        return
    for p in paths:
        typer.echo(p.stem)

@app.command()
def schedule(
    source: str = typer.Option(...),
    template: str = typer.Option(...),
    format: str = typer.Option("both"),
    interval: int = typer.Option(None, help="Run every N minutes"),
    daily_hour: int = typer.Option(9, help="Daily run hour, 0-23"),
):
    """Schedule recurring report generation."""
    if interval is None and not 0 <= daily_hour <= 23:
        raise typer.BadParameter("daily-hour must be between 0 and 23")
    run_schedule(source, template, format, interval, daily_hour)

if __name__ == "__main__":
    app()
