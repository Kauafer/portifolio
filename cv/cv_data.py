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
    "Fiz a calculadora de frete com piso mínimo ANTT e pedágio pela API da NDD Cargo, e o fluxo de análise de crédito de cliente com bloqueio de contrato.",
    "Implementei o motor de fluxos de aprovação (frete acima do orçamento, NF-e complementar com escalonamento, reembolso, chamados de TI com fila de deploy) com notificações push e WhatsApp.",
]

FOX_BULLETS_EN = [
    "On Fox360 (NestJS + Prisma + PostgreSQL + Redis), built the React Native (Expo) mobile app with auth, pending items, attachments and push notifications, plus the web app with Gantt, org chart, notification center and custom theme.",
    "Built the Brazilian tax filing generator (SPED EFD ICMS/IPI) for two group companies, with ICMS assessment, inventory records and automatic SPED × ERP reconciliation.",
    "Rebuilt the Tax Monitor: daily invoice audit, e-invoice events via Tronbox, rural tax (Funrural) assessment, retail receipts (NFC-e/SAT), PIS/COFINS reports and tax-code corrections carried into the filings.",
    "Created the ERP accounting module: trial balance with drill-down, bulk reclassification, automatic journal entries and invoice × payment reconciliation.",
    "Integrated AI (Claude) into legal contract auditing, including checks for Brazil's new IBS/CBS taxes, and built AI ticket diagnosis with screenshot vision.",
    "Built the freight calculator with the ANTT legal minimum rate and tolls from the NDD Cargo API, plus the customer credit analysis flow that blocks contracts.",
    "Implemented the approval workflow engine (over-budget freight, auto-generated complementary invoices with escalation, reimbursements, IT tickets with a deploy queue) with push and WhatsApp notifications.",
]

PRODUCTS = [
    {
        "name": "Rankds",
        "tagline_en": "CS2 community servers and tournaments",
        "tagline_pt": "Servidores e campeonatos de CS2",
        "desc_en": "CS2 servers (retake, 5v5 mix, duels, KZ) on my own Linux VPS with a C# plugin that streams match stats to the API. Steam login, player ranking and monthly league, tournaments with map veto that configures the match server automatically, VIP subscription (Mercado Pago) with skin inventory and 3D preview, referrals, Discord bot and SEO.",
        "desc_pt": "Servidores de CS2 (retake, mix 5v5, duels, KZ) em VPS Linux própria, com plugin em C# que envia as estatísticas das partidas para a API. Login Steam, ranking e liga mensal, campeonatos com veto de mapas que configura o servidor da partida sozinho, VIP pago (Mercado Pago) com inventário de skins e prévia 3D, indicação de amigos, bot do Discord e SEO.",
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
        "name": "TheBehindLab",
        "tagline_en": "AI tooling SaaS",
        "tagline_pt": "SaaS de ferramentas de IA",
        "desc_en": "Visual node-graph flow editor, AI-driven monitoring with Claude and Stripe subscriptions.",
        "desc_pt": "Editor visual de fluxos (node graph), monitoramento com IA (Claude) e assinaturas via Stripe.",
        "stack": ["Next.js", "Hono", "Prisma", "Claude API", "Stripe"],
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
        "title": "Full-Stack Developer · Mid-Level",
        "sections": {
            "summary": "Summary", "skills": "Skills", "experience": "Experience",
            "products": "Products I built", "education": "Education & Languages",
        },
        "summary": (
            "Full-stack developer who owns features end to end: database modeling, API design, web and mobile "
            "interfaces and cloud deployment. At Fox I built fiscal, accounting and workflow systems that run the "
            "company's daily operations in production. On my own, I designed and shipped five SaaS products from "
            "scratch, including payments, AI integrations, auth and infrastructure. Strict TypeScript, typed Python, "
            "root-cause debugging and small, reviewable PRs."
        ),
        "company": "Fox Grãos",
        "role": "Full-Stack Developer",
        "period": "Mar 2026 – Dec 2026",
        "place": "Agribusiness · Goiás, Brazil",
        "job_summary": "220 merged PRs across 4 production repositories: the group's ERP (fiscal, accounting, finance), operations CRM, Fox360 and the farmer app.",
        "products_note": "From zero to production, independently: frontend, backend, database, payments and infrastructure.",
        "education": [
            ("B.Sc. in Computer Science · PUC Goiás", "In progress"),
        ],
        "languages": "Portuguese (native) · English (intermediate: reads and writes technical English comfortably)",
        "bullets": FOX_BULLETS_EN,
        "skill_idx": 0,
        "location": CONTACT["location_en"],
        "tagline_key": "tagline_en",
        "desc_key": "desc_en",
    },
    "pt": {
        "title": "Desenvolvedor Full-Stack · Pleno",
        "sections": {
            "summary": "Resumo", "skills": "Competências", "experience": "Experiência",
            "products": "Produtos que construí", "education": "Formação e Idiomas",
        },
        "summary": (
            "Desenvolvedor full-stack que assume features de ponta a ponta: modelagem de banco, design de APIs, "
            "interfaces web e mobile e deploy em nuvem. Na Fox, construí sistemas fiscais, contábeis e de fluxo de "
            "aprovação que rodam a operação diária da empresa em produção. De forma independente, concebi e publiquei "
            "cinco produtos SaaS do zero, com pagamentos, integrações de IA, autenticação e infraestrutura. "
            "TypeScript estrito, Python tipado, diagnóstico de causa raiz e PRs pequenos."
        ),
        "company": "Fox Grãos",
        "role": "Desenvolvedor Full-Stack",
        "period": "mar 2026 – dez 2026",
        "place": "Agronegócio · Goiás",
        "job_summary": "220 PRs mergeados em 4 repositórios de produção: ERP do grupo (fiscal, contábil e financeiro), CRM de operações, Fox360 e app do produtor.",
        "products_note": "Do zero ao deploy, de forma independente: frontend, backend, banco de dados, pagamentos e infraestrutura.",
        "education": [
            ("Bacharelado em Ciência da Computação · PUC Goiás", "Em andamento"),
        ],
        "languages": "Português (nativo) · Inglês (intermediário: leitura e escrita técnica no dia a dia)",
        "bullets": FOX_BULLETS_PT,
        "skill_idx": 1,
        "location": CONTACT["location_pt"],
        "tagline_key": "tagline_pt",
        "desc_key": "desc_pt",
    },
}
