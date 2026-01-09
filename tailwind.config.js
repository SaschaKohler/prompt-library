/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './prompt_library/templates/**/*.html',
    './prompts/templates/**/*.html',
    './accounts/templates/**/*.html',
    './categories/templates/**/*.html',
    './comments/templates/**/*.html',
    './prompt_library/static/**/*.js',
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        bg: {
          light: '#ffffff',
          dark: '#0d1117',
        },
        surface: {
          light: '#f6f8fa',
          dark: '#161b22',
        },
        text: {
          light: '#24292f',
          dark: '#f0f6fc',
          secondary: {
            light: '#57606a',
            dark: '#8b949e',
          },
        },
        border: {
          light: '#d0d7de',
          dark: '#30363d',
        },
        link: {
          light: '#0969da',
          dark: '#58a6ff',
          hover: {
            light: '#0756cc',
            dark: '#79c0ff',
          },
        },
        success: '#238636',
        warning: '#bb8009',
        danger: '#da3633',
        primary: {
          light: '#1f883d',
          dark: '#238636',
        },
        secondary: {
          light: '#6e7781',
          dark: '#8b949e',
        },
      },
      fontFamily: {
        sans: ['Inter', 'ui-sans-serif', 'system-ui', 'sans-serif'],
        mono: ['Fira Code', 'ui-monospace', 'monospace'],
      },
      fontSize: {
        'xs': '0.75rem',
        'sm': '0.875rem',
        'base': '1rem',
        'lg': '1.125rem',
        'xl': '1.25rem',
        '2xl': '1.5rem',
        '3xl': '1.875rem',
        '4xl': '2.25rem',
        '5xl': '3rem',
      },
      spacing: {
        '4.5': '1.125rem',
        '18': '4.5rem',
        '22': '5.5rem',
      },
    },
  },
  plugins: [],
}