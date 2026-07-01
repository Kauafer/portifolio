import { Building2 } from 'lucide-react';
import { useLang } from '@/i18n/LangContext';
import { Section } from '@/components/Section';

export function Experience() {
  const { t } = useLang();

  return (
    <Section id="experience" command={t.sections.experience} note={t.experienceNote}>
      <div className="space-y-6">
        {t.experience.map((exp) => (
          <article
            key={exp.company}
            className="rounded-lg border border-line bg-bg-panel/60 p-6 transition-colors hover:border-term/30 sm:p-8"
          >
            <div className="flex flex-wrap items-start justify-between gap-3">
              <div className="flex items-center gap-3">
                <span className="grid h-10 w-10 place-items-center rounded-md border border-line bg-bg-elevated text-term-bright">
                  <Building2 className="h-5 w-5" />
                </span>
                <div>
                  <h3 className="text-lg font-semibold text-fg">{exp.company}</h3>
                  <p className="text-sm text-term">{exp.role}</p>
                </div>
              </div>
              <div className="text-right text-xs text-muted">
                <p>{exp.period}</p>
                <p>{exp.location}</p>
              </div>
            </div>

            <p className="mt-5 text-sm text-fg/80">{exp.summary}</p>

            <ul className="mt-4 space-y-2.5">
              {exp.bullets.map((bullet, i) => (
                <li key={i} className="flex gap-2.5 text-sm leading-relaxed text-fg/90">
                  <span className="mt-1 shrink-0 text-term">▹</span>
                  <span>{bullet}</span>
                </li>
              ))}
            </ul>

            <div className="mt-6 flex flex-wrap gap-2">
              {exp.stack.map((tech) => (
                <span key={tech} className="chip">
                  {tech}
                </span>
              ))}
            </div>
          </article>
        ))}
      </div>
    </Section>
  );
}
