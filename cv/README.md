# Gerador do currículo

Fonte única do conteúdo em `cv_data.py`, renderizado para PDF (A4, uma página) via Chromium headless.

```bash
uv run --no-project --with playwright python cv/build_cv.py
```

Saída em `public/Curriculo_Kaua_PT.pdf` e `public/Curriculo_Kaua_EN.pdf`, servidos pelo portfólio
e usados como anexo nas candidaturas.

Ao mudar experiência ou produtos, edite `cv_data.py` e rode de novo. Mantenha em sincronia com
`src/i18n/content.ts`.
