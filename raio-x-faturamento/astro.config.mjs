import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://zog-painel-faturamento.vercel.app',
  // CSS embutido no HTML: evita uma requisição que atrasaria a primeira tela no celular.
  build: { inlineStylesheets: 'always' },
});
