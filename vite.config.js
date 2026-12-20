import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// Der "proxy" leitet Anfragen an /api an unseren Transkript-Server weiter,
// damit Frontend und Server wie eine App zusammenarbeiten.
export default defineConfig({
  plugins: [react()],
  // Zweite Seite: Gruppenunterricht-Test unter /lehrer/ (nicht Teil der App)
  build: { rollupOptions: { input: { main: 'index.html', lehrer: 'lehrer/index.html' } } },
  server: {
    proxy: {
      '/api': 'http://localhost:8787',
    },
  },
})
