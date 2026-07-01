import type { ReactNode } from 'react';
import { useReveal } from '@/hooks/useReveal';

interface SectionProps {
  id: string;
  command: string;
  note?: string;
  children: ReactNode;
}

export function Section({ id, command, note, children }: SectionProps) {
  const ref = useReveal<HTMLElement>();

  return (
    <section id={id} ref={ref} className="reveal scroll-mt-24 border-t border-line/60 py-20 sm:py-28">
      <div className="mx-auto w-full max-w-5xl px-5 sm:px-8">
        <header className="mb-10">
          <p className="flex items-center gap-2 text-sm text-muted">
            <span className="text-term">kaua@devkaua</span>
            <span className="text-muted">:</span>
            <span className="text-amber">~</span>
            <span className="text-muted">$</span>
            <span className="text-fg">{command}</span>
          </p>
          {note && <p className="mt-2 text-xs text-muted">{note}</p>}
        </header>
        {children}
      </div>
    </section>
  );
}
