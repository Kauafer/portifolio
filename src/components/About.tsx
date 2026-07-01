import { useLang } from '@/i18n/LangContext';
import { Section } from '@/components/Section';

export function About() {
  const { t } = useLang();

  return (
    <Section id="about" command={t.sections.about}>
      <div className="grid gap-10 lg:grid-cols-[1.4fr_1fr]">
        <div className="space-y-4">
          {t.about.paragraphs.map((p, i) => (
            <p key={i} className="text-base leading-relaxed text-fg/90">
              {p}
            </p>
          ))}
        </div>

        <div className="rounded-lg border border-line bg-bg-panel/60 p-6">
          <p className="text-xs uppercase tracking-wide text-muted">{t.about.principlesLabel}</p>
          <ul className="mt-4 space-y-3">
            {t.about.principles.map((principle) => (
              <li key={principle} className="flex items-center gap-2.5 text-sm text-fg/90">
                <span className="text-term">const</span>
                <span className="text-term-bright">{principle}</span>
              </li>
            ))}
          </ul>
        </div>
      </div>
    </Section>
  );
}
