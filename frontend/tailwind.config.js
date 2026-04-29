/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        ink: '#0b1022',
        card: '#141a33',
        accent: '#19c37d',
        warn: '#f97316',
        bad: '#ef4444'
      }
    },
  },
  plugins: [],
}
