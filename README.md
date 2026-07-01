# devkaua.online — Portfólio

Portfólio pessoal de Kauã Fernandes — Full-Stack Developer.
Estética de terminal, bilíngue (PT/EN), terminal interativo no hero.

## Stack

React 18 · TypeScript · Vite · Tailwind CSS · lucide-react

## Rodar localmente

```bash
npm install
npm run dev      # http://localhost:5173
```

## Build de produção

```bash
npm run build    # gera /dist
npm run preview  # pré-visualiza o build
```

## Deploy (Vercel → devkaua.online)

1. `vercel` ou conectar o repositório no dashboard da Vercel
2. Build command: `npm run build` · Output: `dist`
3. Adicionar o domínio `devkaua.online` em Settings → Domains

## Estrutura

```
src/
  components/   Nav, Hero, InteractiveTerminal, Experience, Products, Stack, About, Contact, Footer
  hooks/        useReveal, useTypewriter
  i18n/         content.ts (conteúdo PT/EN), LangContext.tsx
  App.tsx
```

Todo o conteúdo (textos, projetos, experiência, stack, contatos) fica em `src/i18n/content.ts`.
