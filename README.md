# Scientific Dashboard Renderer

**From a statistics report to an HTML dashboard you can open offline.** If you already have descriptive statistics in JSON, use this renderer to inspect them without setting up a server or installing Python packages.

The dashboard shows observed and missing counts for each column, histograms and summary values for numeric columns, and the most frequent values for other columns.

## Try it with three rows

You'll need Python 3.12. Clone this repository and run the commands below from its root. Save this synthetic report as `report.json`:

```json
{
  "schema_version": "1.0",
  "method": "csv_descriptives",
  "rows": 3,
  "columns": [
    {
      "name": "condition",
      "kind": "non_numeric",
      "observed": 3,
      "missing": 0,
      "top": [["baseline", 2], ["trial", 1]]
    }
  ]
}
```

```sh
python dashboard.py report.json dashboard.html
```

Open `dashboard.html` in your browser. The **condition** card should show **3 observed, 0 missing**, with **baseline: 2** and **trial: 1**. The report and dashboard files are local; no server is needed.

## Use your own report

This renderer expects a version 1.0 `csv_descriptives` JSON report, not a raw CSV. Use the companion [Scientific Statistics Engine](https://github.com/shokoofe-akbari/sci-stat-engine) to summarize your CSV first. The renderer displays the statistics it receives; it does not fit models or run statistical tests. If the generated HTML includes sensitive values, keep it private.

## Run the tests

```sh
python -m unittest discover -v
```

The initial implementation was AI-assisted.
