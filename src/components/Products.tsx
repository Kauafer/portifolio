import { useLang } from '@/i18n/LangContext';
import { Section } from '@/components/Section';

export function Products() {
  const { t } = useLang();

  return (
    <Section id="products" command={t.sections.products} note={t.productsNote}>
      <div className="grid gap-5 sm:grid-cols-2">
        {t.products.map((product) => (
          <article
            key={product.id}
            className="group relative flex flex-col rounded-lg border border-line bg-bg-panel/60 p-6 transition-all hover:-translate-y-0.5 hover:border-term/40 hover:shadow-glow"
          >
            <div className="flex items-center justify-between">
              <h3 className="font-mono text-lg font-semibold text-fg">
                <span className="text-term-bright">~/</span>
                {product.name}
              </h3>
              <span className="rounded border border-term/25 bg-term/5 px-2 py-0.5 text-[10px] uppercase tracking-wide text-term">
                {t.soloRole}
              </span>
            </div>

            <p className="mt-1 text-sm text-term/90">{product.tagline}</p>
            <p className="mt-3 flex-1 text-sm leading-relaxed text-fg/80">{product.description}</p>

            <p className="mt-4 text-xs text-muted">
              <span className="text-term">role:</span> {product.role}
            </p>

            <div className="mt-4 flex flex-wrap gap-2 border-t border-line/70 pt-4">
              {product.stack.map((tech) => (
                <span key={tech} className="chip">
                  {tech}
                </span>
              ))}
            </div>

            {product.href && (
              <a
                href={product.href}
                target="_blank"
                rel="noreferrer"
                aria-label={product.name}
                className="absolute inset-0 rounded-lg"
              />
            )}
          </article>
        ))}
      </div>
    </Section>
  );
}
