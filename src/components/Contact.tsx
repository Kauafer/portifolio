import { useState } from 'react';
import { Check, Copy, ExternalLink } from 'lucide-react';
import { useLang } from '@/i18n/LangContext';
import { Section } from '@/components/Section';

export function Contact() {
  const { t } = useLang();
  const [copied, setCopied] = useState<string | null>(null);

  const copy = async (id: string, value: string) => {
    try {
      await navigator.clipboard.writeText(value);
      setCopied(id);
      window.setTimeout(() => setCopied((prev) => (prev === id ? null : prev)), 1600);
    } catch {
      setCopied(null);
    }
  };

  return (
    <Section id="contact" command={t.sections.contact}>
      <p className="mb-8 text-base text-fg/90">{t.contact.intro}</p>

      <div className="grid gap-4 sm:grid-cols-2">
        {t.contact.links.map((link) => (
          <div
            key={link.id}
            className="flex items-center justify-between gap-4 rounded-lg border border-line bg-bg-panel/60 p-5 transition-colors hover:border-term/30"
          >
            <div className="min-w-0">
              <p className="text-xs text-muted">
                <span className="text-term">$</span> {link.command}
              </p>
              <p className="mt-1 text-sm font-medium text-fg">{link.label}</p>
              <p className="truncate text-sm text-term/90">{link.value}</p>
            </div>
            <div className="flex shrink-0 items-center gap-2">
              {link.id === 'email' && (
                <button
                  type="button"
                  onClick={() => copy(link.id, link.value)}
                  aria-label={t.contact.copy}
                  className="grid h-9 w-9 place-items-center rounded border border-line text-fg transition-colors hover:border-term/40 hover:text-term-bright"
                >
                  {copied === link.id ? <Check className="h-4 w-4 text-term-bright" /> : <Copy className="h-4 w-4" />}
                </button>
              )}
              <a
                href={link.href}
                target={link.href.startsWith('http') ? '_blank' : undefined}
                rel="noreferrer"
                aria-label={link.label}
                className="grid h-9 w-9 place-items-center rounded border border-line text-fg transition-colors hover:border-term/40 hover:text-term-bright"
              >
                <ExternalLink className="h-4 w-4" />
              </a>
            </div>
          </div>
        ))}
      </div>
    </Section>
  );
}
