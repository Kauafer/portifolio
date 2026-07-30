"""Conteudo do curriculo. Fonte unica de verdade para os dois idiomas."""

CONTACT = {
    "email": "kauafernandesferreira@gmail.com",
    "whatsapp": "+55 (62) 99264-8312",
    "location_pt": "Goiás, Brasil",
    "location_en": "Goiás, Brazil",
    "portfolio": "www.devkaua.online",
    "portfolio_href": "https://www.devkaua.online",
    "github": "github.com/Kauafer",
    "github_href": "https://github.com/Kauafer",
    "linkedin": "kauã-fernandes-dev",
    "linkedin_href": "https://www.linkedin.com/in/kau%C3%A3-fernandes-dev",
}

SKILLS = [
    ("Languages", "Linguagens", ["TypeScript", "JavaScript", "Python", "C#", "SQL"]),
    ("Frontend", "Frontend", ["React", "Next.js", "React Native (Expo)", "Angular", "Tailwind", "Vite"]),
    ("Backend", "Backend", ["NestJS", "FastAPI", "Express", "Hono", "ASP.NET Core"]),
    ("Data / ORM", "Dados / ORM", ["PostgreSQL", "MongoDB", "Redis", "Prisma", "SQLAlchemy", "EF Core", "Supabase"]),
    ("Cloud / DevOps", "Cloud / DevOps", ["Railway", "Vercel", "Firebase", "Google Cloud", "AWS S3", "Docker"]),
    ("Integrations", "Integrações", ["Asaas", "Stripe", "Claude AI", "OpenAI", "WhatsApp", "Socket.io", "Resend"]),
]

PRODUCTS = [
    {
        "name": "Scalio",
        "tagline_en": "Field service management SaaS",
        "tagline_pt": "SaaS de field service management",
        "desc_en": "B2B platform: clients, service orders, contracts, finance, inventory, invoice issuance (NFSe), RBAC and dashboards.",
        "desc_pt": "Plataforma B2B: clientes, ordens de serviço, contratos, financeiro, estoque, emissão de NFSe, RBAC e dashboards.",
        "stack": ["React", "FastAPI", "Python", "Supabase", "PostgreSQL", "Railway"],
        "url": "scalio.solutions",
    },
    {
        "name": "Intense",
        "tagline_en": "CRM/ERP for medical clinics",
        "tagline_pt": "CRM/ERP para clínicas",
        "desc_en": "Clinical management with patient scheduling, billing and analytics. C# / .NET backend with Entity Framework Core.",
        "desc_pt": "Gestão clínica com agenda de pacientes, faturamento e analytics. Backend C# / .NET com Entity Framework Core.",
        "stack": ["ASP.NET Core", "C#", "EF Core", "React", "PostgreSQL", "Railway"],
        "url": None,
    },
    {
        "name": "TheBehindLab",
        "tagline_en": "AI tooling SaaS",
        "tagline_pt": "SaaS de ferramentas de IA",
        "desc_en": "Visual node-graph flow editor, AI-based monitoring with Claude and Stripe payments.",
        "desc_pt": "Editor visual de fluxos (node graph), monitoramento por IA com Claude e pagamentos via Stripe.",
        "stack": ["Next.js", "Hono", "Prisma", "Claude AI", "Stripe"],
        "url": None,
    },
    {
        "name": "Universe",
        "tagline_en": "Esports and streaming platform",
        "tagline_pt": "Plataforma de esports e streaming",
        "desc_en": "Admin dashboard, real-time overlay (WebSocket) and TikTok Live integration.",
        "desc_pt": "Painel administrativo, overlay em tempo real (WebSocket) e integração com TikTok Live.",
        "stack": ["Next.js", "FastAPI", "PostgreSQL", "Socket.io", "TikTok Live"],
        "url": "universepro.com.br",
    },
]

FOX_BULLETS_EN = [
    "Fox360, a project and team management platform: NestJS + Prisma + PostgreSQL + Redis backend, React 19 + Vite + Tailwind web and React Native (Expo) mobile app.",
    "Fiscal and financial ERP modules: tax monitor, PIS/COFINS reporting, invoice issuing, and unification of trade, discount notes, accounts payable and accounts receivable into a single flow.",
    "FoxOS, an AI assistant with tool calling on top of the Anthropic (Claude) API, with its own authentication to query and write into the CRM.",
    "Ticket BPM: routing by responsible area, viewer roles, SLA by priority, IT and reimbursement flows, and multiple attachments.",
    "Freight logistics pipeline integrated with the ERP, with server-side search and load scheduling.",
    "End-to-end push notifications (Expo) and WhatsApp notifications (WAHA) across approval flows.",
    "JWT authentication with national-ID login, role-based guards (RBAC) and validated DTOs.",
    "Contributions to the production ERP (Node/Express + MongoDB) and the corporate app (Angular + Ionic + Capacitor).",
]

FOX_BULLETS_PT = [
    "Fox360, plataforma de gestão de projetos e equipes: backend NestJS + Prisma + PostgreSQL + Redis, web React 19 + Vite + Tailwind e app mobile React Native (Expo).",
    "Módulos fiscais e financeiros do ERP: Monitor Fiscal, relatório de PIS/COFINS, emissão de nota fiscal e unificação de Trade, Borderô, Contas a Pagar e Contas a Receber em um fluxo único.",
    "FoxOS, assistente de IA com tool calling sobre a API da Anthropic (Claude), com autenticação própria para consultar e escrever no CRM.",
    "BPM de pendências: roteamento por área responsável, papéis de visualização, SLA por prioridade, fluxos de TI e reembolso, e anexos múltiplos.",
    "Pipeline de logística de frete integrado ao ERP, com busca server-side e agendamento de carga.",
    "Notificações push (Expo) ponta a ponta e notificações via WhatsApp (WAHA) nos fluxos de aprovação.",
    "Autenticação JWT com login por CPF, guards por papel (RBAC) e DTOs validados.",
    "Contribuições no ERP de produção (Node/Express + MongoDB) e no app corporativo (Angular + Ionic + Capacitor).",
]

HOW_I_WORK_EN = [
    "Root-cause diagnosis before patching symptoms.",
    "Propose architecture and align before large features.",
    "Code in English, commits and communication in Portuguese (conventional commits), small PRs.",
    'Strict TypeScript, no "any"; Pydantic/DTOs for I/O validation.',
]

HOW_I_WORK_PT = [
    "Diagnóstico da causa raiz antes de corrigir o sintoma.",
    "Proposta de arquitetura e alinhamento antes de features grandes.",
    "Código em inglês, commits e comunicação em português (conventional commits), PRs pequenos.",
    'TypeScript estrito, sem "any"; Pydantic/DTOs para validação de I/O.',
]

TEXT = {
    "en": {
        "title": "Full-Stack Developer · Mid-Level",
        "labels": {
            "email": "Email", "whatsapp": "WhatsApp", "location": "Location",
            "portfolio": "Portfolio", "github": "GitHub", "linkedin": "LinkedIn",
        },
        "sections": {
            "summary": "Professional Summary", "skills": "Technical Skills",
            "experience": "Professional Experience", "products": "Personal SaaS Projects",
            "how": "How I Work · Education",
        },
        "summary": (
            "Full-stack developer with strong end-to-end ownership: from database modeling and API design to "
            "web and mobile interfaces and cloud deployment. Hands-on experience building and maintaining "
            "production multi-tenant SaaS products, both within a team and fully autonomously. Comfortable "
            "across the entire delivery cycle: architecture, implementation, third-party integrations "
            "(payments, AI, messaging) and shipping. Work driven by clean-code principles (KISS, DRY, YAGNI) "
            "and strict-mode TypeScript."
        ),
        "company": "Fox Grãos",
        "role": "Full-Stack Developer",
        "period": "Mar 2026 - present",
        "industry": "Agribusiness · Brazil",
        "job_summary": (
            "Development team for internal systems: production fiscal and financial ERP, operations CRM and "
            "the new management platforms."
        ),
        "products_note": (
            "Products designed and built independently, from scratch to deployment: frontend, backend, "
            "database, payments and infrastructure."
        ),
        "education": "Education: B.Sc. in Computer Science (in progress)",
        "languages": "Languages: Portuguese (native), English (intermediate)",
        "bullets": FOX_BULLETS_EN,
        "how": HOW_I_WORK_EN,
        "skill_idx": 0,
        "location": CONTACT["location_en"],
        "tagline_key": "tagline_en",
        "desc_key": "desc_en",
    },
    "pt": {
        "title": "Desenvolvedor Full-Stack · Pleno",
        "labels": {
            "email": "Email", "whatsapp": "WhatsApp", "location": "Localização",
            "portfolio": "Portfólio", "github": "GitHub", "linkedin": "LinkedIn",
        },
        "sections": {
            "summary": "Resumo Profissional", "skills": "Competências Técnicas",
            "experience": "Experiência Profissional", "products": "Produtos SaaS Próprios",
            "how": "Como Trabalho · Formação",
        },
        "summary": (
            "Desenvolvedor full-stack com domínio de ponta a ponta: da modelagem de banco e design de APIs "
            "às interfaces web e mobile e ao deploy em nuvem. Experiência prática construindo e mantendo "
            "produtos SaaS multi-tenant em produção, tanto em time quanto de forma totalmente autônoma. "
            "Atuo em todo o ciclo de entrega: arquitetura, implementação, integrações de terceiros "
            "(pagamentos, IA, mensageria) e publicação. Trabalho guiado por princípios de clean code "
            "(KISS, DRY, YAGNI) e TypeScript em modo estrito."
        ),
        "company": "Fox Grãos",
        "role": "Desenvolvedor Full-Stack",
        "period": "mar 2026 - atual",
        "industry": "Agronegócio · Brasil",
        "job_summary": (
            "Time de desenvolvimento dos sistemas internos: ERP fiscal e financeiro em produção, CRM de "
            "operações e as novas plataformas de gestão."
        ),
        "products_note": (
            "Produtos concebidos e construídos de forma independente, do zero ao deploy: frontend, backend, "
            "banco de dados, pagamentos e infraestrutura."
        ),
        "education": "Formação: Bacharelado em Ciência da Computação (em andamento)",
        "languages": "Idiomas: português (nativo), inglês (intermediário)",
        "bullets": FOX_BULLETS_PT,
        "how": HOW_I_WORK_PT,
        "skill_idx": 1,
        "location": CONTACT["location_pt"],
        "tagline_key": "tagline_pt",
        "desc_key": "desc_pt",
    },
}
