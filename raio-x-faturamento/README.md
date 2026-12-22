# Raio-X do Faturamento: página de vendas

Página em **Astro** (site estático, sem framework de UI). A versão anterior, em HTML puro, é a que estava publicada em https://zog-painel-faturamento.vercel.app (projeto Vercel `zog-painel-faturamento`).

- `npm install`, `npm run dev`, `npm run build`, `npm run preview`.
- `src/pages/index.astro`: head e ordem das seções. Cada seção é um arquivo em `src/components/`, com o próprio CSS.
- `src/data/painel.ts`: **todos os números simulados** e os textos da "Leitura da IA". O build falha se os serviços não somarem o total de cada mês.
- `src/scripts/demo.ts`: interações do painel. `src/scripts/pagina.ts`: entrada dos blocos, cena da planilha, encaixe do notebook e barra fixa.
- Conceito visual: "sala de laudo". A linha azul de varredura revela os dados no hero e na cena da planilha.
- Trechos em amarelo (`.fill-me`) são **placeholders** que a Thialla ainda precisa preencher: como enviar os dados, citação a confirmar, trajetória, prazo em meses, respostas do FAQ (sistemas, LGPD, porte mínimo) e CNPJ. Para listar: `grep -rn "fill-me" src/components`.

## Publicar

`vercel --prod` dentro desta pasta. Se o projeto da Vercel estiver ligado ao repositório, defina o Root Directory como `raio-x-faturamento`.
