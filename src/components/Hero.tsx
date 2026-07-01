import { ArrowDown, Mail } from 'lucide-react';
import { useLang } from '@/i18n/LangContext';
import { useTypewriter } from '@/hooks/useTypewriter';
import { Cursor } from '@/components/Cursor';
import { InteractiveTerminal } from '@/components/InteractiveTerminal';

export function Hero() {
  const { t } = useLang();
  const { output, done } = useTypewriter('whoami', { speed: 90, startDelay: 400 });

  return (
    <section id="top" className="relative overflow-hidden pt-28 sm:pt-36">
      <div className="pointer-events-none absolute inset-0 grid-bg" aria-hidden />
      <div className="relative mx-auto grid w-full max-w-6xl gap-12 px-5 pb-20 sm:px-8 lg:grid-cols-[1.05fr_0.95fr] lg:items-center">
        <div>
          <span className="inline-flex items-center gap-2 rounded-full border border-term/30 bg-term/5 px-3 py-1 text-xs text-term-bright">
            <span className="relative flex h-2 w-2">
              <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-term opacity-75" />
              <span className="relative inline-flex h-2 w-2 rounded-full bg-term-bright" />
            </span>
            {t.hero.available}
          </span>

          <p className="mt-8 flex items-center gap-2 text-sm text-muted">
            <span className="text-term">kaua@devkaua</span>
            <span className="text-muted">:</span>
            <span className="text-amber">~</span>
            <span className="text-muted">$</span>
            <span className="text-fg">{output}</span>
            {!done && <Cursor />}
          </p>

          <h1 className="mt-3 font-mono text-4xl font-bold leading-tight tracking-tight text-fg sm:text-5xl md:text-6xl">
            Kauã <span className="text-term-bright">Fernandes</span>
          </h1>
          <p className="mt-3 text-lg text-term sm:text-xl">
            <span className="text-muted">// </span>
            {t.hero.role}
          </p>

          <p className="mt-6 max-w-xl text-balance text-base leading-relaxed text-fg/90 sm:text-lg">
            {t.hero.headline}
          </p>
          <p className="mt-3 max-w-xl text-sm leading-relaxed text-muted">{t.hero.sub}</p>

          <div className="mt-8 flex flex-wrap items-center gap-3">
            <a
              href="#products"
              className="inline-flex items-center gap-2 rounded-md bg-term px-5 py-2.5 text-sm font-semibold text-bg transition-colors hover:bg-term-bright"
            >
              <ArrowDown className="h-4 w-4" />
              {t.hero.ctaProjects}
            </a>
            <a
              href="#contact"
              className="inline-flex items-center gap-2 rounded-md border border-line px-5 py-2.5 text-sm font-medium text-fg transition-colors hover:border-term/40 hover:text-term-bright"
            >
              <Mail className="h-4 w-4" />
              {t.hero.ctaContact}
            </a>
          </div>
        </div>

        <div>
          <InteractiveTerminal />
          <p className="mt-3 text-center text-xs text-muted">
            <span className="text-term">↳</span> {t.hero.terminalHint}
          </p>
        </div>
      </div>
    </section>
  );
}
