"""Gera Curriculo_Kaua_PT.pdf e _EN.pdf a partir de cv_data.py.

Uso:
    python cv/build_cv.py

Requer playwright (pip install playwright && playwright install chromium).
Saida em public/, que e servido pelo portfolio e usado como anexo nas candidaturas.
"""

import sys
from html import escape
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cv_data import CONTACT, PRODUCTS, SKILLS, TEXT  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "public"

CSS = """
@page { size: A4; margin: 11mm 12mm; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Inter', -apple-system, 'Segoe UI', Arial, sans-serif;
       font-size: 8.6pt; line-height: 1.42; color: #1e2430; }
a { color: #1a7f43; text-decoration: none; }
h1 { font-size: 22pt; font-weight: 700; color: #14532d; letter-spacing: -.5px; }
.subtitle { font-size: 10pt; font-weight: 600; color: #384252; margin-top: 2px; }
.contact { margin-top: 7px; font-size: 8pt; color: #384252; }
.contact b { color: #1e2430; font-weight: 600; }
.contact span { margin-right: 13px; white-space: nowrap; }
.rule { height: 2.5px; background: #14532d; margin: 9px 0 0; }
h2 { font-size: 8.4pt; font-weight: 700; color: #14532d; letter-spacing: 1.1px;
     text-transform: uppercase; margin: 13px 0 6px; padding-bottom: 3px;
     border-bottom: 1px solid #d8dee7; }
.summary { text-align: justify; }
table.skills { width: 100%; border-collapse: collapse; }
table.skills td { padding: 2.2px 0; vertical-align: top; }
table.skills td.label { width: 88px; font-weight: 600; font-size: 8pt; color: #384252; }
.chip { display: inline-block; font-family: 'JetBrains Mono', Consolas, monospace; font-size: 7.3pt;
        border: 1px solid #d8dee7; border-radius: 3px; padding: 1px 5px; margin: 0 3px 3px 0;
        color: #384252; background: #f7f9fb; }
.job-head { display: flex; justify-content: space-between; align-items: baseline; }
.job-head .left b { font-size: 10pt; color: #1e2430; }
.job-head .left span { color: #1a7f43; font-weight: 600; font-size: 9.4pt; }
.job-head .right { text-align: right; font-size: 7.9pt; color: #5a6473; }
.job-summary { margin: 4px 0 5px; color: #384252; }
ul { list-style: none; }
li { position: relative; padding-left: 11px; margin-bottom: 2.6px; text-align: justify; }
li:before { content: '▸'; position: absolute; left: 0; color: #1a7f43; font-size: 7.5pt; }
.note { font-style: italic; color: #5a6473; margin-bottom: 6px; font-size: 8.2pt; }
.product { margin-bottom: 6px; }
.product .head b { font-size: 9.4pt; }
.product .head span { color: #1a7f43; font-weight: 600; }
.product .head a { font-family: 'JetBrains Mono', Consolas, monospace; font-size: 7.4pt; color: #5a6473; }
.product .stack { font-family: 'JetBrains Mono', Consolas, monospace; font-size: 7.3pt;
                  color: #5a6473; margin-top: 1px; }
.two-col { display: flex; gap: 22px; }
.two-col ul { flex: 1; }
.footer { margin-top: 9px; padding-top: 6px; border-top: 1px solid #d8dee7;
          font-style: italic; font-size: 8pt; color: #5a6473; }
"""


def render(lang: str) -> str:
    t = TEXT[lang]
    idx = t["skill_idx"]
    labels = t["labels"]

    contact_html = (
        f'<span><b>{labels["email"]}:</b> {CONTACT["email"]}</span>'
        f'<span><b>{labels["whatsapp"]}:</b> {CONTACT["whatsapp"]}</span>'
        f'<span><b>{labels["location"]}:</b> {t["location"]}</span>'
        f'<span><b>{labels["portfolio"]}:</b> '
        f'<a href="{CONTACT["portfolio_href"]}">{CONTACT["portfolio"]}</a></span>'
        f'<span><b>{labels["github"]}:</b> '
        f'<a href="{CONTACT["github_href"]}">{CONTACT["github"]}</a></span>'
        f'<span><b>{labels["linkedin"]}:</b> '
        f'<a href="{CONTACT["linkedin_href"]}">{CONTACT["linkedin"]}</a></span>'
    )

    skills_rows = "".join(
        f'<tr><td class="label">{escape(group[idx])}</td><td>'
        + "".join(f'<span class="chip">{escape(item)}</span>' for item in group[2])
        + "</td></tr>"
        for group in SKILLS
    )

    bullets = "".join(f"<li>{escape(b)}</li>" for b in t["bullets"])

    products_html = ""
    for p in PRODUCTS:
        url = (
            f' &nbsp;<a href="https://{p["url"]}">{p["url"]}</a>' if p.get("url") else ""
        )
        products_html += (
            f'<div class="product"><div class="head"><b>{escape(p["name"])}</b> · '
            f'<span>{escape(p[t["tagline_key"]])}</span>{url}</div>'
            f'<div>{escape(p[t["desc_key"]])}</div>'
            f'<div class="stack">{" · ".join(escape(s) for s in p["stack"])}</div></div>'
        )

    half = (len(t["how"]) + 1) // 2
    col1 = "".join(f"<li>{escape(x)}</li>" for x in t["how"][:half])
    col2 = "".join(f"<li>{escape(x)}</li>" for x in t["how"][half:])

    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
  <h1>Kauã Fernandes Ferreira</h1>
  <div class="subtitle">{escape(t["title"])}</div>
  <div class="contact">{contact_html}</div>
  <div class="rule"></div>

  <h2>{escape(t["sections"]["summary"])}</h2>
  <div class="summary">{escape(t["summary"])}</div>

  <h2>{escape(t["sections"]["skills"])}</h2>
  <table class="skills">{skills_rows}</table>

  <h2>{escape(t["sections"]["experience"])}</h2>
  <div class="job-head">
    <div class="left"><b>{escape(t["company"])}</b> · <span>{escape(t["role"])}</span></div>
    <div class="right">{escape(t["period"])}<br>{escape(t["industry"])}</div>
  </div>
  <div class="job-summary">{escape(t["job_summary"])}</div>
  <ul>{bullets}</ul>

  <h2>{escape(t["sections"]["products"])}</h2>
  <div class="note">{escape(t["products_note"])}</div>
  {products_html}

  <h2>{escape(t["sections"]["how"])}</h2>
  <div class="two-col"><ul>{col1}</ul><ul>{col2}</ul></div>

  <div class="footer">{escape(t["education"])} &nbsp;|&nbsp; {escape(t["languages"])}</div>
</body></html>"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        for lang, filename in (("pt", "Curriculo_Kaua_PT.pdf"), ("en", "Curriculo_Kaua_EN.pdf")):
            html_path = OUT_DIR / f".cv_{lang}.html"
            html_path.write_text(render(lang), encoding="utf-8")
            page = browser.new_page()
            page.goto(html_path.as_uri())
            page.wait_for_timeout(2500)
            out = OUT_DIR / filename
            page.pdf(path=str(out), format="A4", print_background=True)
            page.close()
            html_path.unlink()
            print(f"{filename}: {out.stat().st_size // 1024} KB")
        browser.close()


if __name__ == "__main__":
    main()
