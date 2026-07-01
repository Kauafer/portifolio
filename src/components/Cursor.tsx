export function Cursor({ className = '' }: { className?: string }) {
  return (
    <span
      aria-hidden
      className={`inline-block h-[1.05em] w-[0.55em] translate-y-[0.12em] bg-term-bright animate-blink ${className}`}
    />
  );
}
