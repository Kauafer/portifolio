import type { Config } from 'tailwindcss';

export default {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        bg: {
          DEFAULT: '#0A0B0D',
          panel: '#0E1113',
          elevated: '#12161A',
        },
        term: {
          DEFAULT: '#22C55E',
          bright: '#4ADE80',
          dim: '#15803D',
        },
        amber: '#E5B567',
        line: '#1B2320',
        muted: '#7E8C86',
        fg: '#C7D2CC',
      },
      fontFamily: {
        mono: ['"JetBrains Mono"', 'ui-monospace', 'SFMono-Regular', 'monospace'],
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
      boxShadow: {
        glow: '0 0 0 1px rgba(34,197,94,0.25), 0 0 24px -6px rgba(34,197,94,0.35)',
        card: '0 1px 0 0 rgba(255,255,255,0.03) inset, 0 12px 40px -20px rgba(0,0,0,0.8)',
      },
      keyframes: {
        blink: {
          '0%, 49%': { opacity: '1' },
          '50%, 100%': { opacity: '0' },
        },
        'reveal-up': {
          from: { opacity: '0', transform: 'translateY(16px)' },
          to: { opacity: '1', transform: 'translateY(0)' },
        },
        scan: {
          '0%': { transform: 'translateY(-100%)' },
          '100%': { transform: 'translateY(100%)' },
        },
      },
      animation: {
        blink: 'blink 1.1s step-end infinite',
        'reveal-up': 'reveal-up 0.6s cubic-bezier(0.16,1,0.3,1) forwards',
        scan: 'scan 6s linear infinite',
      },
    },
  },
  plugins: [],
} satisfies Config;
