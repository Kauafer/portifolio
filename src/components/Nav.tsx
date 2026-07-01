import { useEffect, useState } from 'react';
import { Github, Terminal } from 'lucide-react';
import { useLang } from '@/i18n/LangContext';

const GITHUB = 'https://github.com/Kauafer';

export function Nav() {
  const { lang, t, toggle } = useLang();
  const [scrolled, setScrolled] = useState(false);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 24);
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    return () => window.removeEventListener('scroll', onScroll);
  }, []);

  const items: { id: string; label: string }[] = [
    { id: 'about', label: t.nav.about },
    { id: 'experience', label: t.nav.experience },
    { id: 'products', label: t.nav.products },
    { id: 'stack', label: t.nav.stack },
    { id: 'contact', label: t.nav.contact },
  ];

  return (
    <header
      className={`fixed inset-x-0 top-0 z-50 transition-colors duration-300 ${
        scrolled ? 'border-b border-line bg-bg/80 backdrop-blur-md' : 'border-b border-transparent'
      }`}
    >
      <nav className="mx-auto flex h-16 w-full max-w-6xl items-center justify-between px-5 sm:px-8">
        <a href="#top" className="group flex items-center gap-2 font-mono text-sm font-medium">
          <Terminal className="h-4 w-4 text-term-bright" />
          <span className="text-fg">devkaua</span>
          <span className="text-term">.online</span>
        </a>

        <div className="hidden items-center gap-1 md:flex">
          {items.map((item) => (
            <a
              key={item.id}
              href={`#${item.id}`}
              className="rounded px-3 py-1.5 text-sm text-muted transition-colors hover:bg-bg-elevated hover:text-term-bright"
            >
              {item.label}
            </a>
          ))}
        </div>

        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={toggle}
            aria-label="toggle language"
            className="rounded border border-line px-2.5 py-1.5 text-xs font-medium text-fg transition-colors hover:border-term/40 hover:text-term-bright"
          >
            {lang === 'pt' ? 'PT' : 'EN'}
            <span className="text-muted"> / {lang === 'pt' ? 'EN' : 'PT'}</span>
          </button>
          <a
            href={GITHUB}
            target="_blank"
            rel="noreferrer"
            aria-label="GitHub"
            className="rounded border border-line p-2 text-fg transition-colors hover:border-term/40 hover:text-term-bright"
          >
            <Github className="h-4 w-4" />
          </a>
        </div>
      </nav>
    </header>
  );
}
