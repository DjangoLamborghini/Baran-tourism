/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./templates/**/*.html",
    "./core/templates/**/*.html",
  ],
  theme: {
    extend: {
      colors: {
        bronze: "#cd7f32",
        charcoal: "#1a1a1a",
      },
    },
  },
  plugins: [],
}
