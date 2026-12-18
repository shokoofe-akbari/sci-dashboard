"""Render a v1 statistics report to a standalone, local HTML dashboard."""
import argparse, html, json
from pathlib import Path

def render(report):
    if report.get("schema_version") != "1.0" or report.get("method") != "csv_descriptives":
        raise ValueError("Expected a v1 CSV descriptives report")
    cards = []
    for c in report["columns"]:
        name = html.escape(str(c["name"]))
        summary = f"<p>{int(c['observed'])} observed; {int(c['missing'])} missing</p>"
        if c["kind"] == "numeric":
            counts = list(map(int, c["histogram"]["counts"]))
            peak = max(counts, default=1) or 1
            bars = "".join(f'<span title="{v} rows" style="height:{max(1, round(100*v/peak))}%"></span>' for v in counts)
            summary += f"<p>Mean {float(c['mean']):.4g} · Median {float(c['median']):.4g}</p>"
            summary += f'<div class="bars" role="img" aria-label="Histogram counts {counts}">{bars}</div>'
            summary += f"<small>Range: {float(c['min']):.4g} to {float(c['max']):.4g}</small>"
        elif c["kind"] == "non_numeric":
            summary += "<ul>" + "".join(f"<li>{html.escape(str(v))}: {int(n)}</li>" for v,n in c["top"]) + "</ul>"
        cards.append(f"<article><h2>{name}</h2>{summary}</article>")
    warnings = "".join(f"<li>{html.escape(str(w))}</li>" for w in report.get("warnings", []))
    return """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Scientific Data Dashboard</title>
<style>body{font:16px system-ui;color:#172444;background:#f0f5fb;margin:0}main{max-width:1050px;margin:auto;padding:2rem}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:1rem}article{padding:1rem;background:white;border-radius:12px;overflow-wrap:anywhere;border:1px solid #d5e0ec}h2{font-size:1.15rem}.bars{height:100px;display:flex;align-items:end;gap:4px;padding-block:.5rem}.bars span{flex:1;background:#12766d;border-radius:4px 4px 0 0}</style>""" + f"<main><header><h1>Scientific Data Dashboard</h1><p>{int(report['rows'])} rows · {len(cards)} columns</p></header><aside><ul>{warnings}</ul></aside><section>{''.join(cards)}</section></main></html>"

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("report", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    a.output.write_text(render(json.loads(a.report.read_text(encoding="utf-8-sig"))), encoding="utf-8")
