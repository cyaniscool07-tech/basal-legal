import { defineConfig } from 'astro/config';

import react from '@astrojs/react';
import tailwindcss from '@tailwindcss/vite';

// URL inchangées : `preserve` sort cgu.astro en /cgu.html et en/index.astro en /en/index.html,
// comme le site écrit à la main (lot 2 de la refonte, 2026-10-30). HTML non compressé pour que
// la comparaison avec l'ancien site reste lisible.
export default defineConfig({
  site: 'https://basal-app.fr',
  build: { format: 'preserve' },
  compressHTML: false,
  integrations: [react()],

  vite: {
    plugins: [tailwindcss()],
    // Sans ça, le serveur de dev sert une version CommonJS de react-dom/client et l'hydratation échoue.
    optimizeDeps: { include: ['react', 'react-dom', 'react-dom/client', 'react/jsx-runtime'] },
  },
});