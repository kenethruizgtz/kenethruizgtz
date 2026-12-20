"""Rebuild the dynamic parts of README.md and evals.svg.

Reads each project's own results file (written when its eval suite ran) and the
notes feed of kenethruizgtz.github.io. Standard library only.

    python scripts/build_readme.py
"""

from __future__ import annotations

import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OWNER = "kenethruizgtz"
SITE = "https://kenethruizgtz.github.io"

# repo, results file, list key, pass key, slug on the site, title, first run (from each README)
PROJECTS = [
    ("agente-siniestros-demo", "resultados/metricas.json", "casos", "acierto", "claims-agent", "Insurance claims", (44, 50)),
    ("digital-worker-facturas", "resultados/ejecucion.json", "filas", "acierto", "ap-digital-worker", "Supplier invoices", (21, 30)),
    ("agente-cobros-demo", "resultados/ejecucion.json", "filas", "acierto", "collections-agent", "Collections", (15, 20)),
    ("agente-retencion-demo", "resultados/evaluacion.json", "filas", "correcto", "retention-agent", "Telecom retention", (23, 30)),
    ("agente-devoluciones-demo", "resultados/evaluacion.json", "filas", "correcto", "returns-agent", "Fashion returns", (4, 20)),
    ("asistente-alquiler-demo", "resultados/evaluacion.json", "filas", "correcto", "rental-assistant", "Flat rentals", (24, 25)),
    ("check-calls-demo", "resultados/evaluacion.json", "casos", "ok", "check-call-agent", "Freight check calls", (19, 20)),
    ("outbound-sanitario-demo", "resultados/ejecucion.json", "filas", None, "outbound-program", "Outbound sales", (2, 15)),
]


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "profile-readme-builder"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def load_runs() -> list[dict]:
    runs = []
    for repo, path, key, pass_key, slug, title, first in PROJECTS:
        data = json.loads(fetch(f"https://raw.githubusercontent.com/{OWNER}/{repo}/HEAD/{path}"))
        cases = data[key]
        passes = [bool(c[pass_key]) if pass_key else True for c in cases]
        runs.append(
            dict(repo=repo, slug=slug, title=title, first=first, passes=passes,
                 passed=sum(passes), total=len(passes), ran=data.get("fecha", ""))
        )
    return runs


def render_svg(runs: list[dict]) -> str:
    cell, gap, right, top, row_h = 10, 3, 84, 78, 30
    left = 28 + max(len(r["title"]) for r in runs) * 8 + 24
    per_row = max(r["total"] for r in runs)
    width = left + per_row * (cell + gap) + right
    height = top + len(runs) * row_h + 40
    passed = sum(r["passed"] for r in runs)
    total = sum(r["total"] for r in runs)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" '
        f'aria-label="Test results: {passed} of {total} cases passing across {len(runs)} agents">',
        "<style>text{font-family:'Helvetica Neue',Arial,sans-serif}"
        ".t{fill:#f1f1ef;font-size:14px}.m{fill:#9b9b98;font-size:12px}.s{fill:#f1f1ef;font-size:15px;font-weight:700}"
        ".h{fill:#f1f1ef;font-size:18px;font-weight:800}</style>",
        f'<rect width="{width}" height="{height}" fill="#111111"/>',
        f'<rect width="{width}" height="8" fill="#e4002b"/>',
        f'<text x="28" y="46" class="h">Every square is one test case</text>',
        f'<text x="{width - 28}" y="46" class="s" text-anchor="end">{passed}/{total} pass</text>',
    ]
    for i, r in enumerate(runs):
        y = top + i * row_h
        out.append(f'<text x="28" y="{y + 10}" class="t">{escape(r["title"])}</text>')
        for j, ok in enumerate(r["passes"]):
            x = left + j * (cell + gap)
            out.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{"#f1f1ef" if ok else "#e4002b"}"/>')
        out.append(f'<text x="{width - 28}" y="{y + 10}" class="s" text-anchor="end">{r["passed"]}/{r["total"]}</text>')
    latest = max(r["ran"] for r in runs)[:10]
    out.append(
        f'<text x="28" y="{height - 20}" class="m">Read from each repo\'s results file. Latest test run {latest}. Red means failing.</text>'
    )
    out.append("</svg>")
    return "\n".join(out) + "\n"


def render_table(runs: list[dict]) -> str:
    """Two-column grid of projects: screenshot, name, first run and final score, links."""
    cells = []
    for r in runs:
        f, page = r["first"], f'{SITE}/work/{r["slug"]}/'
        cells.append(
            f'<td width="50%" valign="top"><a href="{page}"><img src="{SITE}/shots/{r["slug"]}-sm.jpg" '
            f'alt="{escape(r["title"])} demo" width="100%"></a><br>'
            f'<b><a href="{page}">{escape(r["title"])}</a></b><br>'
            f'First run {f[0]}/{f[1]}, now <b>{r["passed"]}/{r["total"]}</b> · '
            f'<a href="https://github.com/{OWNER}/{r["repo"]}">code</a></td>'
        )
    rows = ["<tr>" + "".join(cells[i:i + 2]) + "</tr>" for i in range(0, len(cells), 2)]
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def render_notes() -> str | None:
    try:
        root = ET.fromstring(fetch(f"{SITE}/rss.xml"))
    except Exception as exc:  # site not reachable: keep the previous list
        print(f"notes: skipped ({exc})")
        return None
    items = []
    for item in list(root.iter("item"))[:5]:
        title = item.findtext("title", "").strip()
        link = item.findtext("link", "").strip()
        date = item.findtext("pubDate", "")
        try:
            day = datetime.strptime(date[:16], "%a, %d %b %Y").strftime("%Y-%m-%d")
        except ValueError:
            day = ""
        items.append(f"- [{title}]({link}), {day}")
    return "\n".join(items) if items else None


def replace_chunk(content: str, marker: str, chunk: str) -> str:
    pattern = re.compile(rf"<!-- {marker} starts -->.*<!-- {marker} ends -->", re.DOTALL)
    return pattern.sub(f"<!-- {marker} starts -->\n{chunk}\n<!-- {marker} ends -->", content)


def main() -> None:
    runs = load_runs()
    (ROOT / "evals.svg").write_text(render_svg(runs))
    readme = ROOT / "README.md"
    content = readme.read_text()
    content = replace_chunk(content, "work", render_table(runs))
    notes = render_notes()
    if notes:
        content = replace_chunk(content, "notes", notes)
    readme.write_text(content)
    print(f"{sum(r['passed'] for r in runs)}/{sum(r['total'] for r in runs)} cases across {len(runs)} agents")


if __name__ == "__main__":
    main()
