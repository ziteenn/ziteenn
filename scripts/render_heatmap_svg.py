#!/usr/bin/env python3
import json, math
from pathlib import Path
from datetime import date, timedelta

DATA = Path("data/contributions.json")
OUT = Path("contrib-heatmap.svg")
PALETTE = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353", "#69f0a0"]

def main():
    payload = json.loads(DATA.read_text(encoding="utf-8"))
    days = {d["date"]: d["level"] for d in payload["days"]}
    if not days:
        raise RuntimeError("No contribution data.")
    end = date.fromisoformat(max(days))
    start = end - timedelta(days=370)
    while start.weekday() != 6:  # Sunday
        start -= timedelta(days=1)

    cell, gap = 13, 3
    left, top = 22, 20
    cols, rows = 53, 7
    width = left + cols * (cell + gap) + 8
    height = top + rows * (cell + gap) + 52

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" rx="12" fill="#0d1117" stroke="#30363d"/>',
        '<g>'
    ]
    idx = 0
    for col in range(cols):
        for row in range(rows):
            d = start + timedelta(days=col*7 + row)
            level = days.get(d.isoformat(), 0)
            x = left + col*(cell+gap)
            y = top + row*(cell+gap)
            delay = idx * 0.012
            out.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{PALETTE[min(level,5)]}" opacity="0">'
                f'<animate attributeName="opacity" from="0" to="1" begin="{delay:.3f}s" dur="0.18s" fill="freeze"/></rect>'
            )
            idx += 1
    total = sum(1 for d in payload["days"] if d["level"] > 0)
    out += [
        '</g>',
        f'<text x="{left}" y="{height-18}" fill="#8b949e" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="11">{total} active days in the last year</text>',
        f'<text x="{width-120}" y="{height-18}" fill="#8b949e" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="11">Less</text>'
    ]
    for i, color in enumerate(PALETTE):
        x = width - 88 + i*13
        out.append(f'<rect x="{x}" y="{height-28}" width="10" height="10" rx="2" fill="{color}"/>')
    out.append('</svg>')
    OUT.write_text("\n".join(out), encoding="utf-8")
    print(f"Wrote {OUT}")

if __name__ == "__main__":
    main()
