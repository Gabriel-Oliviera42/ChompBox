/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'slate': {
          950: '#020617',
          900: '#0f172a',
          800: '#1e293b',
        },
        'crimson': {
          700: '#dc2626',
        },
        'ruby': {
          600: '#dc2626',
        }
      }
    },
  },
  plugins: [],
}
