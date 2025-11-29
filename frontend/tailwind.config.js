/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // Enhanced brand colors with deeper primary
        primary: {
          DEFAULT: '#6A5AF9',
          50: '#F5F3FF',
          100: '#EDE9FE',
          200: '#DDD6FE',
          300: '#C4B5FD',
          400: '#A78BFA',
          500: '#6A5AF9',
          600: '#5B4BD8',
          700: '#4C3DB7',
          800: '#3D2F96',
          900: '#2E2175',
        },
        secondary: '#F97316',
        success: '#22C55E',
        info: '#3B82F6',
        warning: '#F59E0B',
        // Subtle background tints
        background: {
          light: '#F9FAFC',
          card: 'rgba(255, 255, 255, 0.85)',
          glass: 'rgba(255, 255, 255, 0.55)',
          accent: 'rgba(106, 90, 249, 0.02)',
        },
      },
      fontFamily: {
        sans: ['Inter', 'ui-sans-serif', 'system-ui', 'sans-serif'],
        display: ['Poppins', 'Inter', 'ui-sans-serif', 'system-ui'],
        mono: ['JetBrains Mono', 'Menlo', 'Monaco', 'Courier New', 'monospace'],
      },
      fontSize: {
        // Professional SaaS typography scale
        'h1': ['24px', { lineHeight: '1.3', fontWeight: '600' }],
        'h2': ['18px', { lineHeight: '1.4', fontWeight: '600' }],
        'card-title': ['16px', { lineHeight: '1.5', fontWeight: '500' }],
        'body': ['14px', { lineHeight: '1.6', fontWeight: '400' }],
        'caption': ['12px', { lineHeight: '1.5', fontWeight: '400' }],
      },
      borderRadius: {
        '3xl': '1.5rem',
        '4xl': '2rem',
        '5xl': '2.5rem',
      },
      boxShadow: {
        // Softer, more professional shadows
        'soft': '0 2px 8px rgba(0, 0, 0, 0.05)',
        'card': '0 4px 20px rgba(0, 0, 0, 0.05)',
        'card-hover': '0 8px 30px rgba(0, 0, 0, 0.08)',
        'glass': '0 4px 24px rgba(106, 90, 249, 0.08)',
        'glow': '0 0 15px rgba(106, 90, 249, 0.4)',
        'inner-glow': 'inset 0 1px 2px rgba(255, 255, 255, 0.4)',
        'float': '0 8px 32px rgba(0, 0, 0, 0.06)',
      },
      backdropBlur: {
        xs: '2px',
        sm: '4px',
        DEFAULT: '8px',
        md: '12px',
        lg: '16px',
        xl: '24px',
      },
      animation: {
        'glow-pulse': 'glow-pulse 2s ease-in-out infinite',
      },
      keyframes: {
        'glow-pulse': {
          '0%, 100%': { opacity: '1' },
          '50%': { opacity: '0.6' },
        },
      },
    },
  },
  plugins: [],
}
