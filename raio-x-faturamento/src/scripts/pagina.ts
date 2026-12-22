// Entrada dos blocos ao rolar
const entrada = new IntersectionObserver((itens) => {
  for (const i of itens) if (i.isIntersecting) {
    i.target.classList.add('in');
    entrada.unobserve(i.target);
  }
}, { threshold: 0.15 });
document.querySelectorAll('.rv').forEach((e) => entrada.observe(e));

// Cena "da planilha ao painel": a posição da rolagem move a linha de varredura.
// O laço só roda enquanto a cena está na tela.
const cena = document.getElementById('cena')!;
if (matchMedia('(prefers-reduced-motion:no-preference)').matches) {
  let visivel = false;
  const quadro = () => {
    if (!visivel) return;
    const r = cena.getBoundingClientRect();
    const bruto = -r.top / (r.height - innerHeight);
    const p = Math.min(1, Math.max(0, (bruto - 0.12) / 0.68)); // folga no início e no fim para ler
    cena.style.setProperty('--p', p.toFixed(4));
    cena.style.setProperty('--o', p > 0 && p < 1 ? '1' : '0');
    cena.classList.toggle('virou', p > 0.6);
    requestAnimationFrame(quadro);
  };
  new IntersectionObserver(([i]) => {
    const antes = visivel;
    visivel = i.isIntersecting;
    if (visivel && !antes) requestAnimationFrame(quadro);
  }).observe(cena);
}

// Notebook: ajusta a cena de 1344x756 à largura disponível, mantendo a tela em foco.
const janela = document.getElementById('notebook')!;
const cenario = janela.firstElementChild as HTMLElement;
new ResizeObserver(([{ contentRect: { width: w, height: h } }]) => {
  const s = Math.max(w / (w < 900 ? 700 : 1344), h / 756);
  const limite = (v: number, max: number) => Math.min(0, Math.max(max, v));
  cenario.style.setProperty('--s', String(s));
  cenario.style.setProperty('--dx', `${limite(w / 2 - 815 * s, w - 1344 * s)}px`);
  cenario.style.setProperty('--dy', `${limite(h / 2 - 400 * s, h - 756 * s)}px`);
}).observe(janela);

// Barra fixa do celular: some no hero, na cena da planilha, na oferta e no fim.
const fixa = document.getElementById('fixa')!;
const visiveis = new Set<Element>();
const guarda = new IntersectionObserver((itens) => {
  for (const i of itens) i.isIntersecting ? visiveis.add(i.target) : visiveis.delete(i.target);
  const mostrar = visiveis.size === 0;
  fixa.classList.toggle('on', mostrar);
  fixa.inert = !mostrar;
}, { rootMargin: '-89px 0px 0px' }); // desconta o topo fixo
for (const s of ['.hero .btn', '#cena', '#oferta', '.final .btn']) guarda.observe(document.querySelector(s)!);
