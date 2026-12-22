// Dados SIMULADOS, só para ilustrar o painel. Valores em R$ mil.
// Cada linha é um serviço; cada coluna, um mês de 2026.
export const MESES = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'];
export const MESES_LONGOS = [
  'Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho',
  'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro',
];

export const SERVICOS = [
  { nome: 'Consultas', valores: [94, 88, 99, 101, 98, 101, 106, 107, 104, 111, 111, 118] },
  { nome: 'Internação', valores: [70, 64, 74, 77, 73, 77, 82, 83, 79, 86, 84, 96] },
  { nome: 'Exames', valores: [58, 54, 62, 64, 61, 64, 67, 68, 65, 70, 70, 74] },
  { nome: 'Cirurgias', valores: [48, 44, 52, 54, 52, 55, 58, 59, 57, 61, 60, 69] },
  { nome: 'Vacinas', valores: [28, 27, 33, 35, 32, 31, 31, 32, 31, 33, 34, 31] },
  { nome: 'Outros', valores: [20, 19, 21, 21, 21, 21, 22, 22, 22, 23, 21, 24] },
];

export const TOTAIS = MESES.map((_, m) => SERVICOS.reduce((soma, s) => soma + s.valores[m], 0));
export const MAIOR = Math.max(...TOTAIS);

export const ANOS = [
  { ano: 2024, valor: 3.31 },
  { ano: 2025, valor: 3.79 },
  { ano: 2026, valor: 4.26 },
];

export const CENARIOS = [
  { id: 'conservador', nome: 'Conservador', valor: 4.52, alta: 6, mensal: 377 },
  { id: 'provavel', nome: 'Provável', valor: 4.73, alta: 11, mensal: 394 },
  { id: 'otimista', nome: 'Otimista', valor: 4.98, alta: 17, mensal: 415 },
];

export const fmt = (n: number, casas = 0) =>
  n.toLocaleString('pt-BR', { minimumFractionDigits: casas, maximumFractionDigits: casas });
export const variacao = (de: number, para: number) => (para / de - 1) * 100;
export const comSinal = (v: number, casas = 0) => {
  const r = Number(v.toFixed(casas));
  return `${r > 0 ? '+' : r < 0 ? '−' : ''}${fmt(Math.abs(r), casas)}%`;
};

export function leituraDoMes(m: number): string {
  if (m === 1) return 'fevereiro é o mês mais fraco. Planeje férias da equipe e campanhas de check-up para esse período.';
  if (m === 0) return `o ano abriu em R$ ${TOTAIS[0]} mil. Use janeiro como referência para medir os próximos meses.`;
  const v = variacao(TOTAIS[m - 1], TOTAIS[m]);
  // Serviço que mais mexeu no resultado, na mesma direção do total.
  const maior = SERVICOS.map((s) => ({ nome: s.nome, d: s.valores[m] - s.valores[m - 1] }))
    .sort((a, b) => (v >= 0 ? b.d - a.d : a.d - b.d))[0];
  return v >= 0
    ? `${MESES_LONGOS[m].toLowerCase()} subiu ${fmt(v, 1)}%. O maior ganho veio de ${maior.nome.toLowerCase()}, com R$ ${maior.d} mil a mais que no mês anterior.`
    : `${MESES_LONGOS[m].toLowerCase()} caiu ${fmt(-v, 1)}%. A maior perda veio de ${maior.nome.toLowerCase()}, com R$ ${-maior.d} mil a menos que no mês anterior.`;
}

export function leituraComparativo(a: number, b: number): string {
  if (a === b) return 'escolha dois meses diferentes para ver o que mudou.';
  if (a === 10 && b === 11) return 'vacinas caíram 9%. Confira os lembretes de revacinação enviados no mês.';
  const d = SERVICOS.map((s) => ({ nome: s.nome, v: variacao(s.valores[a], s.valores[b]) })).sort((x, y) => x.v - y.v);
  const pior = d[0], melhor = d[d.length - 1];
  const parte = (x: { nome: string; v: number }) => `${x.nome} (${comSinal(x.v)})`;
  if (pior.v >= 0) return `nenhum serviço caiu. O maior avanço foi em ${parte(melhor)}.`;
  if (melhor.v <= 0) return `nenhum serviço cresceu. A maior queda foi em ${parte(pior)}.`;
  return `maior avanço em ${parte(melhor)} e maior queda em ${parte(pior)}.`;
}

export function leituraServico(i: number): string {
  if (i === 0) return 'três serviços concentram 70% da receita. Uma queda neles pesa no mês inteiro.';
  const s = SERVICOS[i];
  const melhor = s.valores.indexOf(Math.max(...s.valores));
  return `${s.nome.toLowerCase()} ${s.nome === 'Internação' ? 'foi' : 'foram'} de R$ ${s.valores[0]} mil em janeiro a R$ ${s.valores[11]} mil em dezembro. O melhor mês foi ${MESES_LONGOS[melhor].toLowerCase()}.`;
}

// Trava de coerência: o build falha se os números da página deixarem de fechar entre si.
const esperado = [318, 296, 341, 352, 337, 349, 366, 371, 358, 384, 380, 412];
if (TOTAIS.some((t, i) => t !== esperado[i])) throw new Error('Os serviços não somam o total de cada mês em painel.ts');
