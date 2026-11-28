import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

// base: './' permite publicar a pasta dist em qualquer subcaminho (Netlify, Vercel, GitHub Pages)
export default defineConfig({
  base: './',
  plugins: [react(), tailwindcss()],
  build: {
    // fontes embutidas no CSS: carregam em qualquer lugar (inclusive em pré-visualizações que bloqueiam arquivos de fonte)
    assetsInlineLimit: (file: string) => (file.endsWith('.woff2') ? true : undefined),
  },
})
