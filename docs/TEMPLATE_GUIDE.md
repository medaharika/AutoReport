# YAML Template Guide

A template needs `name` and `title`.

The `analysis` section controls statistics, grouping, trends and anomaly detection.

Example:

```yaml
analysis:
  group_by: [region]
  metrics: [sales, quantity]
  trends:
    date_column: date
    value_column: sales
    moving_average_window: 7
  anomalies:
    methods: [zscore, iqr]
    threshold: 3.0
```

Charts use a type plus the relevant dataframe columns:

```yaml
charts:
  - type: line
    x: date
    y: sales
    title: Sales Trend
```

Supported chart types: bar, line, pie, scatter, heatmap, histogram.
