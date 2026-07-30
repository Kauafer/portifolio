export type Lang = 'pt' | 'en';

export interface ExperienceEntry {
  company: string;
  role: string;
  period: string;
  location: string;
  summary: string;
  bullets: string[];
  stack: string[];
}

export interface Product {
  id: string;
  name: string;
  tagline: string;
  description: string;
  role: string;
  stack: string[];
  href?: string;
}

export interface StackGroup {
  label: string;
  items: string[];
}

export interface ContactLink {
  id: string;
  label: string;
  value: string;
  href: string;
  command: string;
}

export interface Content {
  nav: { about: string; experience: string; products: string; stack: string; contact: string };
  hero: {
    available: string;
    role: string;
    headline: string;
    sub: string;
    ctaProjects: string;
    ctaContact: string;
    terminalHint: string;
  };
  sections: {
    about: string;
    experience: string;
    products: string;
    stack: string;
    contact: string;
  };
  about: { title: string; paragraphs: string[]; principlesLabel: string; principles: string[] };
  experience: ExperienceEntry[];
  experienceNote: string;
  products: Product[];
  productsNote: string;
  soloRole: string;
  stackGroups: StackGroup[];
  contact: { intro: string; links: ContactLink[]; copy: string; copied: string };
  footer: string;
  terminal: {
    welcome: string[];
    help: string[];
    notFound: (cmd: string) => string;
    cleared: string;
  };
}

const EMAIL = 'kauafernandesferreira@gmail.com';
const WHATSAPP_DISPLAY = '+55 (62) 99264-8312';
const WHATSAPP_HREF = 'https://wa.me/5562992648312';
const GITHUB = 'https://github.com/Kauafer';
const LINKEDIN = 'https://www.linkedin.com/in/kau%C3%A3-fernandes-dev';

const sharedProductsStack: Record<string, string[]> = {
  scalio: ['React', 'FastAPI', 'Python', 'Supabase', 'PostgreSQL', 'Railway'],
  intense: ['ASP.NET Core', 'C#', 'EF Core', 'React', 'PostgreSQL', 'Railway'],
  thebehindlab: ['Next.js', 'Hono', 'Prisma', 'Claude AI', 'Stripe'],
  universe: ['Next.js', 'FastAPI', 'PostgreSQL', 'Socket.io', 'TikTok Live'],
  scaliotrips: ['React', 'TypeScript', 'Vite', 'Tailwind CSS'],
};

const contactBase = (labels: Record<string, string>, resume: { value: string; href: string }): ContactLink[] => [
  { id: 'email', label: labels.email, value: EMAIL, href: `mailto:${EMAIL}`, command: './contact --email' },
  { id: 'whatsapp', label: 'WhatsApp', value: WHATSAPP_DISPLAY, href: WHATSAPP_HREF, command: './contact --whatsapp' },
  { id: 'linkedin', label: 'LinkedIn', value: 'kauã-fernandes-dev', href: LINKEDIN, command: './contact --linkedin' },
  { id: 'github', label: 'GitHub', value: '@Kauafer', href: GITHUB, command: './contact --github' },
  { id: 'resume', label: labels.resume, value: resume.value, href: resume.href, command: './contact --resume' },
];

export const content: Record<Lang, Content> = {
  pt: {
    nav: { about: 'sobre', experience: 'experiência', products: 'produtos', stack: 'stack', contact: 'contato' },
    hero: {
      available: 'disponível para novas propostas',
      role: 'Full-Stack Developer',
      headline: 'Construo aplicações completas, do banco de dados ao deploy.',
      sub: 'Web, mobile e APIs em produção. Do design da arquitetura à entrega, em time ou de forma autônoma.',
      ctaProjects: 'ver produtos',
      ctaContact: 'entrar em contato',
      terminalHint: "digite 'help' e aperte enter",
    },
    sections: {
      about: 'cat about.md',
      experience: 'cat experience/',
      products: 'ls -la products/',
      stack: 'cat stack.json',
      contact: './contact --all',
    },
    about: {
      title: 'sobre',
      paragraphs: [
        'Sou desenvolvedor full-stack e trabalho de ponta a ponta: modelagem de banco, APIs, interface web, aplicativos mobile e deploy em nuvem.',
        'Atuo no time de desenvolvimento da Fox Grãos, mantendo sistemas em produção, e em paralelo concebo e construo meus próprios produtos SaaS, do zero ao ar.',
        'Gosto de diagnosticar a causa raiz antes de corrigir o sintoma, alinhar a arquitetura antes de escrever a feature e manter o código simples o suficiente pra durar.',
      ],
      principlesLabel: 'princípios',
      principles: ['KISS', 'DRY', 'YAGNI', 'TypeScript estrito', 'causa raiz > sintoma'],
    },
    experience: [
      {
        company: 'Fox Grãos',
        role: 'Desenvolvedor Full-Stack',
        period: 'mar 2026, atual',
        location: 'Agronegócio · Brasil',
        summary:
          'Time de desenvolvimento dos sistemas internos: ERP fiscal e financeiro em produção, CRM de operações e as novas plataformas de gestão.',
        bullets: [
          'Fox360, plataforma de gestão de projetos e equipes: backend NestJS + Prisma + PostgreSQL + Redis, web React 19 + Vite + Tailwind e app mobile React Native (Expo).',
          'Módulos fiscais e financeiros do ERP: Monitor Fiscal, relatório de PIS/COFINS, emissão de nota fiscal e unificação de Trade, Borderô, Contas a Pagar e Contas a Receber em um fluxo único.',
          'FoxOS, assistente de IA com tool calling sobre a API da Anthropic (Claude), com autenticação própria para consultar e escrever no CRM.',
          'BPM de pendências: roteamento por área responsável, papéis de visualização, SLA por prioridade, fluxos de TI e reembolso, e anexos múltiplos.',
          'Pipeline de logística de frete integrado ao ERP, com busca server-side e agendamento de carga.',
          'Sistema de notificações push (Expo) ponta a ponta e notificações via WhatsApp (WAHA) para fluxos BPM.',
          'Autenticação JWT com login por CPF, guards por papel (RBAC) e DTOs validados.',
          'Módulo de pipeline de logística com busca server-side integrado ao ERP existente.',
          'Redesign visual completo do produto web: design tokens, Gantt, KPI cards e deep linking.',
          'Contribuições no ERP de produção (Node/Express + MongoDB) e no app corporativo (Angular + Ionic + Capacitor).',
        ],
        stack: ['NestJS', 'React', 'React Native', 'Prisma', 'PostgreSQL', 'Redis', 'Claude AI', 'MongoDB', 'Angular'],
      },
    ],
    experienceNote: '// experiência profissional em ambiente de produção, trabalhando em equipe',
    products: [
      {
        id: 'scalio',
        name: 'Scalio',
        tagline: 'SaaS de field service management',
        description:
          'Plataforma B2B para gestão de serviços em campo: clientes, ordens de serviço, contratos, financeiro, estoque, emissão de NFSe, RBAC e dashboard.',
        role: 'concepção, arquitetura e build completo',
        stack: sharedProductsStack.scalio,
        href: 'https://scalio.solutions',
      },
      {
        id: 'scaliotrips',
        name: 'ScalioTrips',
        tagline: 'Blog de viagem monetizado com PDFs',
        description:
          'Blog de viagem 100% em inglês para público gringo, com PDFs de planejamento de viagem por cidade vendidos a $2 cada.',
        role: 'concepção, arquitetura e build completo',
        stack: sharedProductsStack.scaliotrips,
        href: 'https://scalio.blog',
      },
      {
        id: 'intense',
        name: 'Intense',
        tagline: 'CRM/ERP para clínicas',
        description:
          'Sistema de gestão clínica com agenda de pacientes, faturamento e analytics. Backend em C# / .NET com Entity Framework Core.',
        role: 'concepção, arquitetura e build completo',
        stack: sharedProductsStack.intense,
      },
      {
        id: 'thebehindlab',
        name: 'TheBehindLab',
        tagline: 'SaaS de ferramentas de IA',
        description:
          'Editor visual de fluxos (node graph), monitoramento por IA com Claude e pagamentos via Stripe.',
        role: 'concepção, arquitetura e build completo',
        stack: sharedProductsStack.thebehindlab,
      },
      {
        id: 'universe',
        name: 'Universe',
        tagline: 'Plataforma de esports e streaming',
        description:
          'Painel administrativo, overlay em tempo real (WebSocket) e integração com TikTok Live para campeonatos e transmissões.',
        role: 'concepção, arquitetura e build completo',
        stack: sharedProductsStack.universe,
        href: 'https://www.universepro.com.br',
      },
    ],
    productsNote: '// produtos concebidos e construídos de forma independente, do zero ao deploy',
    soloRole: 'solo builder',
    stackGroups: [
      { label: 'languages', items: ['TypeScript', 'JavaScript', 'Python', 'C#', 'SQL'] },
      { label: 'frontend', items: ['React', 'Next.js', 'React Native (Expo)', 'Angular', 'Tailwind', 'Vite'] },
      { label: 'backend', items: ['NestJS', 'FastAPI', 'Express', 'Hono', 'ASP.NET Core'] },
      { label: 'data', items: ['PostgreSQL', 'MongoDB', 'Redis', 'Prisma', 'SQLAlchemy', 'EF Core', 'Supabase'] },
      { label: 'cloud/devops', items: ['Railway', 'Vercel', 'Firebase', 'Google Cloud', 'AWS S3', 'Docker'] },
      { label: 'integrations', items: ['Asaas', 'Stripe', 'Claude AI', 'OpenAI', 'WhatsApp', 'Socket.io', 'Resend'] },
    ],
    contact: {
      intro: 'Aberto a oportunidades full-stack e projetos. Escolha o canal:',
      links: contactBase(
        { email: 'Email', resume: 'Currículo' },
        { value: 'baixar PDF', href: '/Curriculo_Kaua_PT.pdf' },
      ),
      copy: 'copiar',
      copied: 'copiado!',
    },
    footer: 'construído com react + vite + tailwind · sem templates',
    terminal: {
      welcome: ["kaua@devkaua:~$ sessão iniciada", "digite 'help' para ver os comandos disponíveis"],
      help: [
        'comandos disponíveis:',
        '  whoami      quem sou eu',
        '  about       resumo profissional',
        '  stack       tecnologias que uso',
        '  products    meus produtos (ls)',
        '  contact     canais de contato',
        '  goto <sec>  navega (about|experience|products|stack|contact)',
        '  clear       limpa o terminal',
      ],
      notFound: (cmd) => `comando não encontrado: ${cmd}, digite 'help'`,
      cleared: '',
    },
  },
  en: {
    nav: { about: 'about', experience: 'experience', products: 'products', stack: 'stack', contact: 'contact' },
    hero: {
      available: 'available for new opportunities',
      role: 'Full-Stack Developer',
      headline: 'I build complete applications, from database to deploy.',
      sub: 'Web, mobile and APIs in production. From architecture to shipping, in a team or fully autonomous.',
      ctaProjects: 'view products',
      ctaContact: 'get in touch',
      terminalHint: "type 'help' and hit enter",
    },
    sections: {
      about: 'cat about.md',
      experience: 'cat experience/',
      products: 'ls -la products/',
      stack: 'cat stack.json',
      contact: './contact --all',
    },
    about: {
      title: 'about',
      paragraphs: [
        'I am a full-stack developer working end to end: database modeling, APIs, web interfaces, mobile apps and cloud deployment.',
        'I work on the Fox Grãos development team maintaining production systems, and in parallel I design and build my own SaaS products, from scratch to live.',
        'I like diagnosing the root cause before patching the symptom, aligning architecture before writing the feature, and keeping code simple enough to last.',
      ],
      principlesLabel: 'principles',
      principles: ['KISS', 'DRY', 'YAGNI', 'strict TypeScript', 'root cause > symptom'],
    },
    experience: [
      {
        company: 'Fox Grãos',
        role: 'Full-Stack Developer',
        period: 'Mar 2026, present',
        location: 'Agribusiness · Brazil',
        summary:
          'Development team for internal systems: production fiscal and financial ERP, operations CRM and the new management platforms.',
        bullets: [
          'Fox360, a project and team management platform: NestJS + Prisma + PostgreSQL + Redis backend, React 19 + Vite + Tailwind web and React Native (Expo) mobile app.',
          'Fiscal and financial ERP modules: tax monitor, PIS/COFINS reporting, invoice issuing, and unification of trade, discount notes, accounts payable and accounts receivable into a single flow.',
          'FoxOS, an AI assistant with tool calling on top of the Anthropic (Claude) API, with its own authentication to query and write into the CRM.',
          'Ticket BPM: routing by responsible area, viewer roles, SLA by priority, IT and reimbursement flows, and multiple attachments.',
          'Freight logistics pipeline integrated with the ERP, with server-side search and load scheduling.',
          'End-to-end push-notification system (Expo) and WhatsApp notifications (WAHA) for BPM workflows.',
          'JWT authentication with national-ID login, role-based guards (RBAC) and validated DTOs.',
          'Logistics pipeline module with server-side search integrated with the existing ERP.',
          'Complete visual redesign of the web product: design tokens, Gantt charts, KPI cards and deep linking.',
          'Contributions to the production ERP (Node/Express + MongoDB) and the corporate app (Angular + Ionic + Capacitor).',
        ],
        stack: ['NestJS', 'React', 'React Native', 'Prisma', 'PostgreSQL', 'Redis', 'Claude AI', 'MongoDB', 'Angular'],
      },
    ],
    experienceNote: '// professional experience in a production environment, working in a team',
    products: [
      {
        id: 'scalio',
        name: 'Scalio',
        tagline: 'Field service management SaaS',
        description:
          'B2B platform for field service management: clients, service orders, contracts, finance, inventory, invoice issuance (NFSe), RBAC and dashboards.',
        role: 'concept, architecture and full build',
        stack: sharedProductsStack.scalio,
        href: 'https://scalio.solutions',
      },
      {
        id: 'scaliotrips',
        name: 'ScalioTrips',
        tagline: 'Travel blog monetized with PDFs',
        description:
          'Travel blog fully in English for a global audience, monetized through $2 city travel-planning PDFs.',
        role: 'concept, architecture and full build',
        stack: sharedProductsStack.scaliotrips,
        href: 'https://scalio.blog',
      },
      {
        id: 'intense',
        name: 'Intense',
        tagline: 'CRM/ERP for medical clinics',
        description:
          'Clinical management system with patient scheduling, billing and analytics. C# / .NET backend with Entity Framework Core.',
        role: 'concept, architecture and full build',
        stack: sharedProductsStack.intense,
      },
      {
        id: 'thebehindlab',
        name: 'TheBehindLab',
        tagline: 'AI tooling SaaS',
        description: 'Visual node-graph flow editor, AI-based monitoring with Claude and Stripe payments.',
        role: 'concept, architecture and full build',
        stack: sharedProductsStack.thebehindlab,
      },
      {
        id: 'universe',
        name: 'Universe',
        tagline: 'Esports and streaming platform',
        description:
          'Admin dashboard, real-time overlay (WebSocket) and TikTok Live integration for championships and broadcasts.',
        role: 'concept, architecture and full build',
        stack: sharedProductsStack.universe,
        href: 'https://www.universepro.com.br',
      },
    ],
    productsNote: '// products designed and built independently, from scratch to deploy',
    soloRole: 'solo builder',
    stackGroups: [
      { label: 'languages', items: ['TypeScript', 'JavaScript', 'Python', 'C#', 'SQL'] },
      { label: 'frontend', items: ['React', 'Next.js', 'React Native (Expo)', 'Angular', 'Tailwind', 'Vite'] },
      { label: 'backend', items: ['NestJS', 'FastAPI', 'Express', 'Hono', 'ASP.NET Core'] },
      { label: 'data', items: ['PostgreSQL', 'MongoDB', 'Redis', 'Prisma', 'SQLAlchemy', 'EF Core', 'Supabase'] },
      { label: 'cloud/devops', items: ['Railway', 'Vercel', 'Firebase', 'Google Cloud', 'AWS S3', 'Docker'] },
      { label: 'integrations', items: ['Asaas', 'Stripe', 'Claude AI', 'OpenAI', 'WhatsApp', 'Socket.io', 'Resend'] },
    ],
    contact: {
      intro: 'Open to full-stack opportunities and projects. Pick a channel:',
      links: contactBase(
        { email: 'Email', resume: 'Resume' },
        { value: 'download PDF', href: '/Curriculo_Kaua_EN.pdf' },
      ),
      copy: 'copy',
      copied: 'copied!',
    },
    footer: 'built with react + vite + tailwind · no templates',
    terminal: {
      welcome: ['kaua@devkaua:~$ session started', "type 'help' to see available commands"],
      help: [
        'available commands:',
        '  whoami      who I am',
        '  about       professional summary',
        '  stack       technologies I use',
        '  products    my products (ls)',
        '  contact     contact channels',
        '  goto <sec>  navigate (about|experience|products|stack|contact)',
        '  clear       clear the terminal',
      ],
      notFound: (cmd) => `command not found: ${cmd}, type 'help'`,
      cleared: '',
    },
  },
};
