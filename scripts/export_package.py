"""Export the publication package.

Usage: python scripts/export_package.py
Needs: pip install pypandoc_binary openpyxl ; Microsoft Edge (for PDF, headless print).
Outputs (reports/final/):
  01_main_report.docx / .tex / .html / .pdf   (main report)
  00_executive_summary.docx / .pdf
  data/evidence_database.xlsx                  (all evidence tables)
"""
import os
import shutil
import sqlite3
import subprocess

import openpyxl
import pypandoc
from openpyxl.styles import Font

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REP = os.path.join(ROOT, "reports")
FINAL = os.path.join(REP, "final")
os.makedirs(FINAL, exist_ok=True)
EDGE = next((p for p in [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                         r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"] if os.path.exists(p)), None)
CSS = """body{font-family:Georgia,'Times New Roman',serif;max-width:46em;margin:2em auto;line-height:1.45;color:#191919;font-size:11pt}
h1,h2,h3{font-family:Arial,Helvetica,sans-serif;color:#191919}h2{border-bottom:1px solid #ccc;padding-bottom:.2em;margin-top:1.8em}
table{border-collapse:collapse;font-size:9pt;margin:1em 0;width:100%}th,td{border:1px solid #ccc;padding:3px 5px;vertical-align:top}
th{background:#f2f2f2}img{max-width:100%}code{font-size:9pt}@page{size:A4;margin:18mm}"""


def export(name):
    src = os.path.join(REP, f"{name}.md")
    base = os.path.join(FINAL, name)
    args = ["--resource-path", REP]
    pypandoc.convert_file(src, "docx", outputfile=base + ".docx", extra_args=args + ["--toc"])
    pypandoc.convert_file(src, "latex", outputfile=base + ".tex", extra_args=["-s"])
    css = os.path.join(FINAL, "report.css")
    open(css, "w", encoding="utf-8").write(CSS)
    pypandoc.convert_file(src, "html", outputfile=base + ".html",
                          extra_args=args + ["-s", "--toc", "--embed-resources", "--css", css,
                                             "--metadata", "title=Behind the High"])
    if EDGE:
        subprocess.run([EDGE, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={base}.pdf", "file:///" + (base + ".html").replace("\\", "/")],
                       check=False, timeout=180, capture_output=True)
    return [p for p in (base + ext for ext in (".docx", ".tex", ".html", ".pdf")) if os.path.exists(p)]


def xlsx():
    con = sqlite3.connect(os.path.join(ROOT, "data", "evidence.sqlite"))
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    for table in ["sources", "claims", "contradictions", "audit_findings", "hypotheses"]:
        cur = con.execute(f"SELECT * FROM {table}")
        ws = wb.create_sheet(table)
        ws.append([d[0] for d in cur.description])
        for c in ws[1]:
            c.font = Font(bold=True)
        for row in cur:
            ws.append(list(row))
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions
    out = os.path.join(ROOT, "data", "evidence_database.xlsx")
    wb.save(out)
    return out


if __name__ == "__main__":
    for n in ["01_main_report", "00_executive_summary"]:
        print(n, export(n))
    if os.path.exists(os.path.join(FINAL, "00_executive_summary.tex")):
        os.remove(os.path.join(FINAL, "00_executive_summary.tex"))
    print(xlsx())
