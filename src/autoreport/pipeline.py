from pathlib import Path
from urllib.parse import urlparse
import base64
import pandas as pd
from .config import load_template
from .ingestion.adapters import create_adapter
from .analysis.statistics import summary_statistics, group_by_analysis, correlation_matrix
from .analysis.trends import trend_analysis, seasonality_summary
from .analysis.anomalies import anomaly_summary
from .visualization.factory import ChartFactory
from .reporting.html_report import render_html
from .reporting.pdf_report import render_pdf

def _data_uri(path):
    return "data:image/png;base64," + base64.b64encode(Path(path).read_bytes()).decode()

def build_narrative(stats, trend, anomalies, group_df):
    parts = [f"The dataset contains {stats['rows']:,} rows and {stats['columns']} columns."]
    if trend.get("available"):
        parts.append(f"The {trend['value_column']} trend is {trend['direction'].lower()}.")
        if trend.get("growth_rate") is not None:
            parts.append(f"The overall growth rate is {trend['growth_rate']:.2f}%.")
    total = anomalies.get("total_flagged_rows", 0)
    parts.append(f"{total} rows were flagged by at least one anomaly method.")
    if group_df is not None and len(group_df):
        parts.append("Grouped analysis was included in the report.")
    return " ".join(parts)

def generate_report(source, template_path, output_format="both", output_dir="reports", source_type=None, query=None):
    template = load_template(template_path)
    adapter = create_adapter(source, source_type, query)
    df = adapter.read()
    if df.empty:
        raise ValueError("The dataset is empty.")
    analysis_cfg = template.get("analysis", {})
    stats = summary_statistics(df)
    group_df = group_by_analysis(df, analysis_cfg.get("group_by"), analysis_cfg.get("metrics"))
    corr = correlation_matrix(df)
    trend_cfg = analysis_cfg.get("trends", {})
    trend = trend_analysis(df, trend_cfg.get("date_column"), trend_cfg.get("value_column"), trend_cfg.get("moving_average_window", 7)) if trend_cfg else {"available": False}
    seasonality = seasonality_summary(df, trend_cfg.get("date_column"), trend_cfg.get("value_column")) if trend_cfg else {"available": False}
    anomaly_cfg = analysis_cfg.get("anomalies", {})
    anomalies = anomaly_summary(df, anomaly_cfg.get("methods", ["zscore","iqr"]), anomaly_cfg.get("threshold", 3.0))
    chart_dir = Path(output_dir) / "charts"
    chart_paths, interactive = [], []
    for cfg in template.get("charts", []):
        if cfg.get("type") == "heatmap" and corr is not None:
            chart_paths.append(ChartFactory.create_static(corr, cfg, chart_dir))
            if output_format in ("html","both"):
                interactive.append(ChartFactory.create_interactive(corr, cfg).to_html(full_html=False, include_plotlyjs="cdn"))
        else:
            chart_paths.append(ChartFactory.create_static(df, cfg, chart_dir))
            if output_format in ("html","both"):
                interactive.append(ChartFactory.create_interactive(df, cfg).to_html(full_html=False, include_plotlyjs=False))
    chart_objects = [{"title": p.stem.replace("_"," ").title(), "data_uri": _data_uri(p)} for p in chart_paths]
    narrative = build_narrative(stats, trend, anomalies, group_df)
    results = {}
    output = Path(output_dir)
    if output_format in ("html","both"):
        p = render_html(output/"html"/f"{Path(template_path).stem}_report.html", template["title"], stats, group_df, trend, anomalies, chart_objects, interactive, narrative)
        results["html"] = str(p)
    if output_format in ("pdf","both"):
        p = render_pdf(output/"pdf"/f"{Path(template_path).stem}_report.pdf", template["title"], stats, trend, anomalies, chart_paths, narrative)
        results["pdf"] = str(p)
    return results
