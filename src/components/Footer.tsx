import { useLang } from '@/i18n/LangContext';

export function Footer() {
  const { t } = useLang();
  const year = 2026;

  return (
    <footer className="border-t border-line py-10">
      <div className="mx-auto flex w-full max-w-5xl flex-col items-center justify-between gap-3 px-5 text-xs text-muted sm:flex-row sm:px-8">
        <p>
          <span className="text-term">©</span> {year} Kauã Fernandes · devkaua.online
        </p>
        <p>{t.footer}</p>
      </div>
    </footer>
  );
}
