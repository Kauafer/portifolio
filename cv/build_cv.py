"""Gera Curriculo_Kaua_PT.pdf e _EN.pdf a partir de cv_data.py.

Uso:
    uv run --with playwright python cv/build_cv.py

Usa o Chromium do Playwright se estiver instalado; senao, cai para o Microsoft Edge da maquina.
Saida em public/, que e servido pelo portfolio e usado como anexo nas candidaturas.
"""

import sys
from html import escape
from pathlib import Path

from playwright.sync_api import Browser, Error, Playwright, sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cv_data import CONTACT, PRODUCTS, SKILLS, TEXT  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "public"

CSS = """
@page { size: A4; margin: 0; }
:root { --ink: #111827; --body: #374151; --muted: #6b7280; --line: #e5e7eb;
        --accent: #1d4ed8; --accent-soft: #eff6ff; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Inter', 'Segoe UI', Arial, sans-serif; font-size: 8.8pt; line-height: 1.42;
       color: var(--body); padding: 9mm 14mm 7mm; }
a { color: inherit; text-decoration: none; }

header { display: flex; justify-content: space-between; align-items: flex-end; gap: 16px;
         padding-bottom: 10px; border-bottom: 2px solid var(--ink); }
h1 { font-size: 23pt; white-space: nowrap; font-weight: 800; color: var(--ink); letter-spacing: -.8px; line-height: 1.05; }
.title { margin-top: 4px; font-size: 10.5pt; font-weight: 600; color: var(--accent); }
.contact { text-align: right; font-size: 7.9pt; line-height: 1.6; color: var(--body); white-space: nowrap; }
.contact a { color: var(--ink); font-weight: 500; }
.contact .sep { color: #cbd5e1; margin: 0 5px; }

section { margin-top: 9px; }
h2 { display: flex; align-items: center; gap: 8px; font-size: 8.2pt; font-weight: 700;
     color: var(--ink); letter-spacing: 1.4px; text-transform: uppercase; margin-bottom: 6px; }
h2::after { content: ''; flex: 1; height: 1px; background: var(--line); }

.summary { text-align: justify; }

.skills { display: grid; grid-template-columns: 92px 1fr; row-gap: 3px; }
.skills .label { font-weight: 600; color: var(--ink); font-size: 8.2pt; }
.skills .items { color: var(--body); }
.skills .items i { font-style: normal; color: #cbd5e1; margin: 0 4px; }

.job-head { display: flex; justify-content: space-between; align-items: baseline; }
.job-head .role { font-size: 10pt; font-weight: 700; color: var(--ink); }
.job-head .role span { color: var(--accent); }
.job-head .meta { font-size: 8pt; color: var(--muted); text-align: right; }
.job-head.other { margin-top: 6px; }
.job-head.other .role { font-size: 9pt; }
.job-summary { margin: 2px 0 4px; color: var(--muted); font-style: italic; }

ul { padding-left: 13px; }
li { margin-bottom: 2px; text-align: justify; padding-left: 2px; }
li::marker { color: var(--accent); }

.note { color: var(--muted); font-style: italic; margin-bottom: 6px; }
.product { padding: 1px 0 1px 9px; border-left: 2.5px solid var(--accent); margin-bottom: 6px; }
.product .head { display: flex; justify-content: space-between; align-items: baseline; gap: 10px; }
.product .name { font-size: 9.4pt; font-weight: 700; color: var(--ink); }
.product .tag { font-weight: 600; color: var(--accent); }
.product .url { font-size: 7.6pt; color: var(--muted); margin-left: 4px; }
.product .stack { font-size: 7.2pt; color: var(--muted); white-space: nowrap;
                  font-family: 'JetBrains Mono', Consolas, monospace; }
.product .desc { text-align: justify; }

.edu { display: flex; justify-content: space-between; align-items: baseline; }
.edu b { color: var(--ink); font-weight: 600; }
.edu span { color: var(--muted); font-size: 8pt; }
.langs { margin-top: 3px; }
"""


def contact_html(lang: str) -> str:
    t = TEXT[lang]
    sep = '<span class="sep">|</span>'
    line1 = sep.join([
        f'<a href="mailto:{CONTACT["email"]}">{CONTACT["email"]}</a>',
        escape(CONTACT["whatsapp"]),
    ])
    line2 = sep.join([
        f'<a href="{CONTACT["portfolio_href"]}">{CONTACT["portfolio"]}</a>',
        f'<a href="{CONTACT["github_href"]}">{CONTACT["github"]}</a>',
        f'<a href="{CONTACT["linkedin_href"]}">{escape(CONTACT["linkedin"])}</a>',
    ])
    return f"<div>{line1}</div><div>{line2}</div><div>{escape(t['location'])}</div>"


def render(lang: str) -> str:
    t = TEXT[lang]
    s = t["sections"]

    skills = "".join(
        f'<div class="label">{escape(group[t["skill_idx"]])}</div>'
        f'<div class="items">{"<i>·</i>".join(escape(item) for item in group[2])}</div>'
        for group in SKILLS
    )

    bullets = "".join(f"<li>{escape(b)}</li>" for b in t["bullets"])

    products = ""
    for p in PRODUCTS:
        url = f'<a class="url" href="https://{p["url"]}">{p["url"]}</a>' if p.get("url") else ""
        products += (
            f'<div class="product"><div class="head"><div><span class="name">{escape(p["name"])}</span> · '
            f'<span class="tag">{escape(p[t["tagline_key"]])}</span>{url}</div>'
            f'<div class="stack">{" · ".join(escape(x) for x in p["stack"])}</div></div>'
            f'<div class="desc">{escape(p[t["desc_key"]])}</div></div>'
        )

    other_jobs = "".join(
        f'<div class="job-head other"><div class="role">{escape(company)} · <span>{escape(role)}</span></div>'
        f'<div class="meta">{escape(period)}</div></div>'
        for company, role, period in t.get("other_jobs", [])
    )

    education = "".join(
        f'<div class="edu"><b>{escape(course)}</b><span>{escape(status)}</span></div>'
        for course, status in t["education"]
    )

    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header>
  <div><h1>Kauã Fernandes Ferreira</h1><div class="title">{escape(t["title"])}</div></div>
  <div class="contact">{contact_html(lang)}</div>
</header>

<section><h2>{escape(s["summary"])}</h2><p class="summary">{escape(t["summary"])}</p></section>

<section><h2>{escape(s["skills"])}</h2><div class="skills">{skills}</div></section>

<section><h2>{escape(s["experience"])}</h2>
  <div class="job-head">
    <div class="role">{escape(t["company"])} · <span>{escape(t["role"])}</span></div>
    <div class="meta">{escape(t["period"])} · {escape(t["place"])}</div>
  </div>
  <div class="job-summary">{escape(t["job_summary"])}</div>
  <ul>{bullets}</ul>
  {other_jobs}
</section>

<section><h2>{escape(s["products"])}</h2>
  <div class="note">{escape(t["products_note"])}</div>
  {products}
</section>

<section><h2>{escape(s["education"])}</h2>{education}</section>

<section><h2>{escape(s["languages"])}</h2><div>{escape(t["languages"])}</div></section>
</body></html>"""


# set_content resolve antes das webfonts; sem isso o PDF sai as vezes com a fonte de fallback
FONTS_LOADED_JS = """async () => {
  const specs = ['400 10px Inter', '600 10px Inter', '700 10px Inter', '800 10px Inter',
                 '400 10px "JetBrains Mono"'];
  await Promise.all(specs.map((s) => document.fonts.load(s)));
  await document.fonts.ready;
  return specs.every((s) => document.fonts.check(s));
}"""


def launch_browser(playwright: Playwright) -> Browser:
    try:
        return playwright.chromium.launch()
    except Error:
        return playwright.chromium.launch(channel="msedge")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        browser = launch_browser(playwright)
        for lang, filename in (("pt", "Curriculo_Kaua_PT.pdf"), ("en", "Curriculo_Kaua_EN.pdf")):
            page = browser.new_page()
            page.set_content(render(lang), wait_until="networkidle")
            loaded = page.evaluate(FONTS_LOADED_JS)
            if not loaded:
                raise RuntimeError("Fonte Inter nao carregou (sem internet?). PDF nao gerado.")
            out = OUT_DIR / filename
            page.pdf(path=str(out), format="A4", print_background=True, prefer_css_page_size=True)
            page.close()
            print(f"{filename}: {out.stat().st_size // 1024} KB")
        browser.close()


if __name__ == "__main__":
    main()
