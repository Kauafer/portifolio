import { createContext, useCallback, useContext, useMemo, useState, type ReactNode } from 'react';
import { content, type Content, type Lang } from '@/i18n/content';

interface LangContextValue {
  lang: Lang;
  t: Content;
  toggle: () => void;
  setLang: (lang: Lang) => void;
}

const LangContext = createContext<LangContextValue | null>(null);

const getInitialLang = (): Lang => {
  if (typeof navigator === 'undefined') return 'pt';
  return navigator.language.toLowerCase().startsWith('pt') ? 'pt' : 'en';
};

export function LangProvider({ children }: { children: ReactNode }) {
  const [lang, setLang] = useState<Lang>(getInitialLang);

  const toggle = useCallback(() => setLang((prev) => (prev === 'pt' ? 'en' : 'pt')), []);

  const value = useMemo<LangContextValue>(
    () => ({ lang, t: content[lang], toggle, setLang }),
    [lang, toggle],
  );

  return <LangContext.Provider value={value}>{children}</LangContext.Provider>;
}

export function useLang(): LangContextValue {
  const ctx = useContext(LangContext);
  if (!ctx) throw new Error('useLang must be used within LangProvider');
  return ctx;
}
