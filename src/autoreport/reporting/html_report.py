from pathlib import Path
from datetime import datetime
from jinja2 import Environment, BaseLoader
import json

TEMPLATE = """
<!doctype html><html><head><meta charset="utf-8"><title>{{ title }}</title>
<style>
body{font-family:Arial,sans-serif;margin:40px;color:#1f2937} h1{color:#163b65}
.card{padding:16px;border:1px solid #ddd;border-radius:10px;margin:12px 0}
table{border-collapse:collapse;width:100%;margin:10px 0}th,td{border:1px solid #ddd;padding:8px;text-align:left}
th{background:#eef3f8}.chart{margin:25px 0} .small{color:#667085}
</style></head><body>
<h1>{{ title }}</h1><p class="small">Generated {{ generated }}</p>
<div class="card"><h2>Dataset</h2><p>Rows: {{ stats.rows }} | Columns: {{ stats.columns }} | Missing values: {{ stats.missing_values }}</p></div>
<div class="card"><h2>Narrative Summary</h2><p>{{ narrative }}</p></div>
<div class="card"><h2>Statistics</h2>
<table><tr><th>Column</th><th>Mean</th><th>Median</th><th>Std Dev</th><th>Min</th><th>Max</th></tr>
{% for c,v in stats.numeric.items() %}<tr><td>{{c}}</td><td>{{"%.2f"|format(v.mean)}}</td><td>{{"%.2f"|format(v.median)}}</td><td>{{"%.2f"|format(v.std)}}</td><td>{{"%.2f"|format(v.min)}}</td><td>{{"%.2f"|format(v.max)}}</td></tr>{% endfor %}
</table></div>
{% if group_html %}<div class="card"><h2>Group Analysis</h2>{{ group_html|safe }}</div>{% endif %}
{% if trend.available %}<div class="card"><h2>Trend</h2><p>{{trend.direction}}{% if trend.growth_rate is not none %}; growth rate {{"%.2f"|format(trend.growth_rate)}}%{% endif %}</p></div>{% endif %}
<div class="card"><h2>Anomalies</h2><pre>{{ anomaly_json }}</pre></div>
{% for chart in charts %}<div class="chart"><h2>{{chart.title}}</h2><img src="{{chart.data_uri}}" style="max-width:100%"></div>{% endfor %}
{% for html in interactive %}<div class="chart">{{html|safe}}</div>{% endfor %}
</body></html>
"""

def render_html(path, title, stats, group_df, trend, anomalies, charts, interactive, narrative):
    env = Environment(loader=BaseLoader())
    template = env.from_string(TEMPLATE)
    group_html = group_df.to_html(index=False, classes="table") if group_df is not None else ""
    html = template.render(
        title=title, generated=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        stats=stats, group_html=group_html, trend=trend,
        anomaly_json=json.dumps(anomalies, indent=2), charts=charts,
        interactive=interactive, narrative=narrative
    )
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(html, encoding="utf-8")
    return Path(path)
