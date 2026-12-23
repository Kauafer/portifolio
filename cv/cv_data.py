"""Conteudo do curriculo. Fonte unica de verdade para os dois idiomas."""

CONTACT = {
    "email": "kauafernandesferreira@gmail.com",
    "whatsapp": "+55 (62) 99264-8312",
    "location_pt": "Goiás, Brasil · Remoto",
    "location_en": "Goiás, Brazil · Remote (GMT-3)",
    "portfolio": "devkaua.online",
    "portfolio_href": "https://www.devkaua.online",
    "github": "github.com/Kauafer",
    "github_href": "https://github.com/Kauafer",
    "linkedin": "in/kauã-fernandes-dev",
    "linkedin_href": "https://www.linkedin.com/in/kau%C3%A3-fernandes-dev",
}

SKILLS = [
    ("Languages", "Linguagens", ["TypeScript", "JavaScript", "Python", "C#", "SQL"]),
    ("Frontend", "Frontend", ["React", "Next.js", "React Native (Expo)", "Angular", "Tailwind CSS", "Vite"]),
    ("Backend", "Backend", ["NestJS", "FastAPI", "Express", "Hono", "ASP.NET Core", "REST", "WebSocket"]),
    ("Data", "Dados", ["PostgreSQL", "MongoDB", "Redis", "Prisma", "SQLAlchemy", "EF Core", "Supabase"]),
    ("Cloud / DevOps", "Cloud / DevOps", ["Docker", "Linux (VPS)", "Railway", "Vercel", "AWS S3", "Firebase", "CI/CD"]),
    ("Integrations", "Integrações", ["Claude / OpenAI APIs", "Stripe", "Mercado Pago", "Asaas", "SEFAZ (NF-e)", "Steam", "WhatsApp", "Discord"]),
]

FOX_BULLETS_PT = [
    "No Fox360 (NestJS + Prisma + PostgreSQL + Redis), construí o app mobile em React Native (Expo) com autenticação, pendências, anexos e push notifications, e a web com Gantt, organograma, central de notificações e tema próprio.",
    "Criei o gerador do SPED EFD ICMS/IPI para duas empresas do grupo, com apuração de ICMS (E116), inventário (H005) e conciliação automática SPED × ERP.",
    "Reconstruí o Monitor Fiscal: auditoria diária de notas, eventos de NF-e via Tronbox, apuração de Funrural, cupons NFC-e/SAT, relatórios de PIS/COFINS e correção de CFOP/CST refletida no SPED.",
    "Criei o módulo contábil do ERP: balancete com drill-down, reclassificação em lote, lançamentos automáticos e conciliação nota fiscal × pagamento.",
    "Integrei IA (Claude) à auditoria jurídica de contratos, com verificação de IBS/CBS da reforma tributária, e criei o diagnóstico de chamados por IA com leitura de prints.",
    "Implementei o motor de fluxos de aprovação (frete acima do orçamento, NF-e complementar com escalonamento, reembolso, chamados de TI com fila de deploy) com push e WhatsApp, além da calculadora de frete com piso ANTT e da análise de crédito de cliente.",
]

FOX_BULLETS_EN = [
    "Built the Fox360 mobile app (React Native / Expo) and web app on NestJS, Prisma, PostgreSQL and Redis: auth, task inbox, attachments, push notifications, Gantt chart and org chart.",
    "Built the tax compliance engine that generates the monthly government tax filings for two group companies and reconciles them against the ERP automatically, replacing a manual process.",
    "Rebuilt the tax monitoring system: daily audit of every issued and received invoice, government e-invoice events and automated tax-code corrections that flow straight into the filings.",
    "Created the ERP accounting module: trial balance with drill-down, bulk reclassification, automatic journal entries and invoice-to-payment reconciliation.",
    "Shipped AI features with the Claude API: contract auditing for Brazil's 2026 tax reform, support-ticket triage that reads screenshots, and an internal assistant with tool calling over the CRM API.",
    "Designed the approval workflow engine (over-budget freight, invoice escalation, reimbursements, IT tickets with a deploy queue) with push and WhatsApp notifications, plus freight pricing and customer credit checks.",
]

PRODUCTS = [
    {
        "name": "Rankds",
        "tagline_en": "CS2 gaming platform",
        "tagline_pt": "Plataforma de CS2",
        "desc_en": "Live product with 191 registered players and 30 teams in its first month. Runs CS2 game servers (5v5 mix, retake, duels) on my own Linux VPS with a custom C# plugin that streams match stats and round data to a FastAPI backend. Steam login, Elo ranking and monthly league, 16-team tournaments with a map veto that configures the match server automatically, VIP and organizer subscriptions, auto-generated highlight clips (Allstar API), Discord bot and SEO.",
        "desc_pt": "Produto no ar com 191 jogadores cadastrados e 30 times no primeiro mês. Servidores de CS2 (mix 5v5, retake, duels) em VPS Linux própria, com plugin em C# que envia estatísticas e round a round para a API em FastAPI. Login Steam, ranking Elo e liga mensal, campeonatos de 16 times com veto de mapas que configura o servidor sozinho, assinaturas VIP e de organizadoras, clipes automáticos dos melhores lances (API do Allstar), bot do Discord e SEO.",
        "stack": ["React 19", "FastAPI", "PostgreSQL", "C#", "Linux", "Railway"],
        "url": "rankds.com.br",
    },
    {
        "name": "Scalio",
        "tagline_en": "Field service SaaS",
        "tagline_pt": "SaaS de field service",
        "desc_en": "Multi-tenant B2B platform: clients, service orders, contracts, finance, inventory, service invoice (NFSe) issuance, RBAC and dashboards.",
        "desc_pt": "Plataforma B2B multi-tenant: clientes, ordens de serviço, contratos, financeiro, estoque, emissão de NFSe, RBAC e dashboards.",
        "stack": ["React", "FastAPI", "Supabase", "PostgreSQL", "Asaas", "Railway"],
        "url": "scalio.solutions",
    },
    {
        "name": "Intense",
        "tagline_en": "CRM/ERP for medical clinics",
        "tagline_pt": "CRM/ERP para clínicas",
        "desc_en": "Clinic management with patient scheduling, billing and analytics, on a C# / .NET backend.",
        "desc_pt": "Gestão clínica com agenda de pacientes, faturamento e analytics, com backend em C# / .NET.",
        "stack": ["ASP.NET Core", "EF Core", "React", "PostgreSQL", "Railway"],
        "url": None,
    },
    {
        "name": "Universe",
        "tagline_en": "Esports and streaming platform",
        "tagline_pt": "Plataforma de esports e streaming",
        "desc_en": "Admin dashboard, real-time stream overlay over WebSocket and TikTok Live integration.",
        "desc_pt": "Painel administrativo, overlay de transmissão em tempo real via WebSocket e integração com TikTok Live.",
        "stack": ["Next.js", "FastAPI", "PostgreSQL", "Socket.io"],
        "url": "universepro.com.br",
    },
]

TEXT = {
    "en": {
        "title": "Full-Stack Developer · React · TypeScript · Python",
        "sections": {
            "summary": "Summary", "skills": "Skills", "experience": "Experience",
            "products": "Projects", "education": "Education", "languages": "Languages",
        },
        "summary": (
            "Full-stack developer who takes features from idea to production: database modeling, API design, web and "
            "mobile interfaces, deployment and monitoring. At Fox Grãos I merged 220 pull requests into 4 production "
            "systems that run the company's tax, accounting and operations. On my own I built and run Rankds, a live "
            "gaming platform with real users, game servers and payments, plus three other SaaS products. I work "
            "async-first with strict TypeScript, typed Python, small reviewable PRs and AI tools like Claude Code."
        ),
        "company": "Fox Grãos",
        "role": "Full-Stack Developer",
        "period": "Mar 2026 – Dec 2026",
        "place": "Agribusiness · Goiás, Brazil",
        "job_summary": "220 merged PRs across 4 production systems used daily by the company: ERP (tax, accounting, finance), operations CRM, Fox360 work management and the farmer app.",
        "products_note": "Built and operated solo, from zero to production: frontend, backend, database, payments and infrastructure.",
        "other_jobs": [("Resultek", "IT Support Specialist", "2025 – 2026")],
        "education": [
            ("B.Sc. in Computer Science · PUC Goiás", "In progress"),
        ],
        "languages": "Portuguese (native) · English (professional: everyday conversation, technical reading and writing)",
        "bullets": FOX_BULLETS_EN,
        "skill_idx": 0,
        "location": CONTACT["location_en"],
        "tagline_key": "tagline_en",
        "desc_key": "desc_en",
    },
    "pt": {
        "title": "Desenvolvedor Full-Stack · React · Python",
        "sections": {
            "summary": "Resumo", "skills": "Competências", "experience": "Experiência",
            "products": "Projetos", "education": "Formação", "languages": "Idiomas",
        },
        "summary": (
            "Desenvolvedor full-stack que assume features de ponta a ponta: modelagem de banco, design de APIs, "
            "interfaces web e mobile e deploy em nuvem. Na Fox, construí sistemas fiscais, contábeis e de fluxo de "
            "aprovação que rodam a operação diária da empresa em produção, com 220 PRs mergeados. De forma independente, "
            "construí e opero a Rankds, plataforma de games no ar com usuários reais, servidores e pagamentos, além de "
            "outros três SaaS. "
            "TypeScript estrito, Python tipado, diagnóstico de causa raiz e PRs pequenos."
        ),
        "company": "Fox Grãos",
        "role": "Desenvolvedor Full-Stack",
        "period": "mar 2026 – dez 2026",
        "place": "Agronegócio · Goiás",
        "job_summary": "220 PRs mergeados em 4 repositórios de produção: ERP do grupo (fiscal, contábil e financeiro), CRM de operações, Fox360 e app do produtor.",
        "products_note": "Do zero ao deploy, de forma independente: frontend, backend, banco de dados, pagamentos e infraestrutura.",
        "other_jobs": [("Resultek", "Especialista em Suporte de TI", "2025 – 2026")],
        "education": [
            ("Bacharelado em Ciência da Computação · PUC Goiás", "Em andamento"),
        ],
        "languages": "Português (nativo) · Inglês (profissional: conversação, leitura e escrita técnica)",
        "bullets": FOX_BULLETS_PT,
        "skill_idx": 1,
        "location": CONTACT["location_pt"],
        "tagline_key": "tagline_pt",
        "desc_key": "desc_pt",
    },
}
