import { useLang } from '@/i18n/LangContext';
import { Section } from '@/components/Section';

export function Stack() {
  const { t } = useLang();

  return (
    <Section id="stack" command={t.sections.stack}>
      <div className="grid gap-x-8 gap-y-8 sm:grid-cols-2">
        {t.stackGroups.map((group) => (
          <div key={group.label}>
            <h3 className="mb-3 flex items-center gap-2 text-sm">
              <span className="text-term">"{group.label}":</span>
              <span className="text-muted">[</span>
            </h3>
            <div className="flex flex-wrap gap-2 pl-4">
              {group.items.map((item) => (
                <span key={item} className="chip">
                  {item}
                </span>
              ))}
            </div>
            <span className="mt-2 block pl-0 text-muted">]</span>
          </div>
        ))}
      </div>
    </Section>
  );
}
