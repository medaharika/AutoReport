from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak

def render_pdf(path, title, stats, trend, anomalies, chart_paths, narrative):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(path), pagesize=A4, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    styles = getSampleStyleSheet()
    story = [Paragraph(title, styles["Title"]), Spacer(1, 12),
             Paragraph("Automated analytics report", styles["Normal"]), Spacer(1, 16),
             Paragraph("Narrative Summary", styles["Heading2"]), Paragraph(narrative, styles["BodyText"]), Spacer(1, 12),
             Paragraph("Dataset Summary", styles["Heading2"]),
             Paragraph(f"Rows: {stats['rows']} | Columns: {stats['columns']} | Missing values: {stats['missing_values']}", styles["BodyText"]),
             Spacer(1, 12)]
    data = [["Column","Mean","Median","Std Dev","Min","Max"]]
    for c,v in stats["numeric"].items():
        data.append([c, f"{v['mean']:.2f}", f"{v['median']:.2f}", f"{v['std']:.2f}", f"{v['min']:.2f}", f"{v['max']:.2f}"])
    if len(data) > 1:
        table = Table(data, repeatRows=1)
        table.setStyle(TableStyle([
            ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#163b65")),
            ("TEXTCOLOR",(0,0),(-1,0),colors.white),
            ("GRID",(0,0),(-1,-1),0.5,colors.grey),
            ("FONTSIZE",(0,0),(-1,-1),8),
            ("PADDING",(0,0),(-1,-1),5),
        ]))
        story += [table, Spacer(1, 16)]
    story += [Paragraph("Trend Analysis", styles["Heading2"])]
    if trend.get("available"):
        growth = trend.get("growth_rate")
        story.append(Paragraph(f"Direction: {trend['direction']}; Growth rate: {growth:.2f}%." if growth is not None else f"Direction: {trend['direction']}.", styles["BodyText"]))
    else:
        story.append(Paragraph("No usable time-series analysis was available.", styles["BodyText"]))
    story += [Spacer(1, 12), Paragraph("Anomaly Detection", styles["Heading2"]),
              Paragraph(str(anomalies), styles["BodyText"]), Spacer(1, 16)]
    for chart in chart_paths:
        story += [Paragraph(chart.stem.replace("_"," ").title(), styles["Heading3"]), Image(str(chart), width=480, height=265), Spacer(1, 10)]
    doc.build(story)
    return Path(path)
