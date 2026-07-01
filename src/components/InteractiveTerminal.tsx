import { useEffect, useRef, useState, type FormEvent } from 'react';
import { useLang } from '@/i18n/LangContext';

interface Line {
  kind: 'in' | 'out';
  text: string;
}

const scrollToSection = (id: string) => {
  const el = document.getElementById(id);
  if (el) el.scrollIntoView({ behavior: 'smooth' });
};

export function InteractiveTerminal() {
  const { t } = useLang();
  const [history, setHistory] = useState<Line[]>([]);
  const [input, setInput] = useState('');
  const bodyRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    setHistory(t.terminal.welcome.map((text) => ({ kind: 'out', text })));
  }, [t]);

  useEffect(() => {
    if (bodyRef.current) bodyRef.current.scrollTop = bodyRef.current.scrollHeight;
  }, [history]);

  const run = (raw: string) => {
    const cmd = raw.trim();
    if (!cmd) return;

    const [base, arg] = cmd.toLowerCase().split(/\s+/);
    const out: string[] = [];

    switch (base) {
      case 'help':
        out.push(...t.terminal.help);
        break;
      case 'whoami':
        out.push('Kauã Fernandes — ' + t.hero.role, t.hero.headline);
        break;
      case 'about':
        out.push(...t.about.paragraphs);
        break;
      case 'stack':
        t.stackGroups.forEach((g) => out.push(`${g.label}: ${g.items.join(', ')}`));
        break;
      case 'products':
      case 'ls':
        t.products.forEach((p) => out.push(`${p.name.padEnd(14)} ${p.tagline}`));
        break;
      case 'contact':
        t.contact.links.forEach((l) => out.push(`${l.label.padEnd(10)} ${l.value}`));
        break;
      case 'goto':
      case 'open': {
        const valid = ['about', 'experience', 'products', 'stack', 'contact'];
        if (arg && valid.includes(arg)) {
          out.push(`> ${arg}`);
          scrollToSection(arg);
        } else {
          out.push(t.terminal.notFound(cmd));
        }
        break;
      }
      case 'clear':
        setHistory([]);
        return;
      case 'sudo':
        out.push('permissão negada: você já tem tudo que precisa aqui :)');
        break;
      default:
        out.push(t.terminal.notFound(base));
    }

    setHistory((prev) => [...prev, { kind: 'in', text: cmd }, ...out.map((text) => ({ kind: 'out' as const, text }))]);
  };

  const onSubmit = (e: FormEvent) => {
    e.preventDefault();
    run(input);
    setInput('');
  };

  return (
    <div
      className="overflow-hidden rounded-lg border border-line bg-bg-panel/90 shadow-card backdrop-blur"
      onClick={() => inputRef.current?.focus()}
    >
      <div className="flex items-center gap-2 border-b border-line bg-bg-elevated px-4 py-2.5">
        <span className="h-3 w-3 rounded-full bg-[#ff5f56]" />
        <span className="h-3 w-3 rounded-full bg-[#ffbd2e]" />
        <span className="h-3 w-3 rounded-full bg-[#27c93f]" />
        <span className="ml-2 text-xs text-muted">kaua@devkaua: ~</span>
      </div>
      <div ref={bodyRef} className="h-56 space-y-1 overflow-y-auto px-4 py-3 text-[13px] leading-relaxed sm:h-64">
        {history.map((line, i) =>
          line.kind === 'in' ? (
            <p key={i} className="text-fg">
              <span className="text-term">kaua@devkaua</span>
              <span className="text-muted">:</span>
              <span className="text-amber">~</span>
              <span className="text-muted">$ </span>
              {line.text}
            </p>
          ) : (
            <p key={i} className="whitespace-pre-wrap text-muted">
              {line.text}
            </p>
          ),
        )}
        <form onSubmit={onSubmit} className="flex items-center gap-2 pt-1">
          <span className="shrink-0 text-term">kaua@devkaua</span>
          <span className="text-muted">:</span>
          <span className="text-amber">~</span>
          <span className="text-muted">$</span>
          <input
            ref={inputRef}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            spellCheck={false}
            autoComplete="off"
            aria-label="terminal input"
            className="w-full flex-1 bg-transparent text-fg caret-term-bright outline-none"
          />
        </form>
      </div>
    </div>
  );
}
