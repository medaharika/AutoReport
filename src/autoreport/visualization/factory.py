from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

class ChartFactory:
    SUPPORTED = {"bar", "line", "pie", "scatter", "heatmap", "histogram"}

    @classmethod
    def create_static(cls, df, config, output_dir):
        kind = config.get("type")
        if kind not in cls.SUPPORTED:
            raise ValueError(f"Unsupported chart type: {kind}")
        output_dir = Path(output_dir); output_dir.mkdir(parents=True, exist_ok=True)
        fig, ax = plt.subplots(figsize=(9, 5))
        title = config.get("title", kind.title())
        x, y = config.get("x"), config.get("y")
        if kind == "bar": sns.barplot(data=df, x=x, y=y, ax=ax)
        elif kind == "line": sns.lineplot(data=df, x=x, y=y, ax=ax)
        elif kind == "pie":
            grouped = df.groupby(x)[y].sum()
            ax.pie(grouped.values, labels=grouped.index, autopct="%1.1f%%")
        elif kind == "scatter": sns.scatterplot(data=df, x=x, y=y, ax=ax)
        elif kind == "histogram": sns.histplot(data=df, x=x or y, ax=ax, kde=True)
        elif kind == "heatmap":
            matrix = df if hasattr(df, "columns") and not x else df.pivot_table(index=x, columns=y, aggfunc="size", fill_value=0)
            sns.heatmap(matrix, annot=True, fmt=".1f", cmap="Blues", ax=ax)
        ax.set_title(title); fig.tight_layout()
        path = output_dir / f"chart_{len(list(output_dir.glob('chart_*.png')))+1}.png"
        fig.savefig(path, dpi=150); plt.close(fig)
        return path

    @classmethod
    def create_interactive(cls, df, config):
        kind = config.get("type")
        x, y = config.get("x"), config.get("y")
        title = config.get("title", kind.title())
        if kind == "bar": return px.bar(df, x=x, y=y, title=title)
        if kind == "line": return px.line(df, x=x, y=y, title=title)
        if kind == "pie": return px.pie(df, names=x, values=y, title=title)
        if kind == "scatter": return px.scatter(df, x=x, y=y, title=title)
        if kind == "histogram": return px.histogram(df, x=x or y, title=title)
        if kind == "heatmap":
            corr = df.corr(numeric_only=True)
            return px.imshow(corr, text_auto=True, title=title)
        raise ValueError(f"Unsupported chart type: {kind}")
