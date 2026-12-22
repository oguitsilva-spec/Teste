import {
  MESES_LONGOS, SERVICOS, TOTAIS, CENARIOS, fmt, variacao, comSinal,
  leituraDoMes, leituraComparativo, leituraServico,
} from '../data/painel';

const $ = <T extends HTMLElement = HTMLElement>(id: string) => document.getElementById(id) as T;
const todos = <T extends HTMLElement = HTMLElement>(s: string) => [...$('demo').querySelectorAll<T>(s)];
const marcar = (botoes: HTMLElement[], n: number) =>
  botoes.forEach((b, i) => b.setAttribute('aria-pressed', String(i === n)));

// Abas
const abas = todos('[role=tab]');
function abrir(n: number) {
  abas.forEach((aba, i) => {
    const ativa = i === n;
    aba.setAttribute('aria-selected', String(ativa));
    aba.tabIndex = ativa ? 0 : -1;
    const p = $(`p${i}`);
    if (ativa && p.hidden) {
      // Volta os gráficos a zero e solta em seguida, para crescerem a cada abertura.
      p.classList.add('zera');
      p.hidden = false;
      p.getBoundingClientRect();
      p.classList.remove('zera');
    } else p.hidden = !ativa;
  });
  // Rola só a faixa de abas; scrollIntoView moveria a página.
  const faixa = abas[n].parentElement!;
  faixa.scrollTo({ left: abas[n].offsetLeft - (faixa.clientWidth - abas[n].offsetWidth) / 2 });
}
abas.forEach((aba, i) => {
  aba.addEventListener('click', () => abrir(i));
  aba.addEventListener('keydown', (e) => {
    const passo = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
    const alvo = passo ? (i + passo + abas.length) % abas.length : e.key === 'Home' ? 0 : e.key === 'End' ? abas.length - 1 : -1;
    if (alvo < 0) return;
    e.preventDefault();
    abrir(alvo);
    abas[alvo].focus({ preventScroll: true });
  });
});

// Evolução mensal
const meses = todos('[data-mes]');
meses.forEach((b, m) => b.addEventListener('click', () => {
  marcar(meses, m);
  $('ev-nome').textContent = `${MESES_LONGOS[m]} de 2026`;
  $('ev-valor').textContent = `R$ ${TOTAIS[m]} mil`;
  $('ev-var').textContent = m ? comSinal(variacao(TOTAIS[m - 1], TOTAIS[m]), 1) : 'Início do ano';
  $('ev-ia').textContent = leituraDoMes(m);
}));

// Comparativo
const de = $<HTMLSelectElement>('cmp-a'), para = $<HTMLSelectElement>('cmp-b');
function comparar() {
  const a = Number(de.value), b = Number(para.value);
  [...$('cmp').children].forEach((linha, i) => {
    const v = SERVICOS[i].valores;
    const barras = linha.querySelectorAll<HTMLElement>('i');
    barras[0].style.setProperty('--v', String(v[a] / 118));
    barras[1].style.setProperty('--v', String(v[b] / 118));
    const d = linha.querySelector('b')!;
    d.textContent = comSinal(variacao(v[a], v[b]));
    d.classList.toggle('cai', v[b] < v[a]);
  });
  $('cmp-total').textContent = comSinal(variacao(TOTAIS[a], TOTAIS[b]), 1);
  $('cmp-ia').textContent = leituraComparativo(a, b);
}
de.addEventListener('change', comparar);
para.addEventListener('change', comparar);
comparar();

// Ranking
const servicos = todos('[data-serv]');
servicos.forEach((b, n) => b.addEventListener('click', () => {
  marcar(servicos, n);
  const { nome, valores } = SERVICOS[n];
  $('rk-nome').textContent = `${nome} em 2026, R$ mil`;
  [...$('rk-mini').children].forEach((c, m) => {
    c.querySelector('em')!.textContent = String(valores[m]);
    // Cada serviço usa a própria escala, para a variação do ano aparecer.
    c.querySelector('i')!.style.setProperty('--v', String(valores[m] / Math.max(...valores)));
  });
  $('rk-ia').textContent = leituraServico(n);
}));

// Projeção
const cenarios = todos('[data-cen]');
cenarios.forEach((b, n) => b.addEventListener('click', () => {
  marcar(cenarios, n);
  const c = CENARIOS[n];
  $('demo').querySelectorAll<HTMLElement | SVGElement>('[data-fut]').forEach((e) => e.classList.toggle('on', e.dataset.fut === String(n)));
  $('pj-valor').textContent = `R$ ${fmt(c.valor, 2)} mi`;
  $('pj-alta').textContent = `+${c.alta}%`;
  $('pj-nome').textContent = c.nome.toLowerCase();
  $('pj-mes').textContent = $('pj-mes2').textContent = `R$ ${c.mensal} mil`;
}));
