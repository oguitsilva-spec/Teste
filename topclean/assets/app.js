// Top Clean Botucatu. Troque aqui o número e as listas para atualizar o site.
const ZAP = '5514997446971';
const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = (s, r = document) => r.querySelector(s);
const zap = t => `https://wa.me/${ZAP}?text=${encodeURIComponent(t)}`;
const icone = n => `<svg aria-hidden="true"><use href="#i-${n}"/></svg>`;

const PECAS = [
  { classe: 'colchao', ic: 'cama', desc: 'Tira manchas, odor de xixi e bolinhas. Leva germicida para o que não se vê.', nome: 'Colchão', img: 'colchao', frase: 'meu colchão', alt: 'Colchão branco limpo' },
  { classe: 'sofa-p', ic: 'sofa', desc: 'Retrátil, fixo ou de canto. Cuidamos da oleosidade, das manchas e do cheiro de pet.', nome: 'Sofá', img: 'cenario', frase: 'meu sofá', alt: 'Sofá creme limpo' },
  { classe: 'cadeira', ic: 'cad', desc: 'Assento, encosto e verso, com gordura e respingo de comida.', nome: 'Cadeiras', img: 'cadeira', frase: 'minhas cadeiras', alt: 'Cadeira de jantar com assento de tecido' },
  { classe: 'poltrona', ic: 'polt', desc: 'Do papai, da sala ou do consultório.', nome: 'Poltrona', img: 'poltrona', frase: 'minha poltrona', alt: 'Poltrona azul-marinho' },
  { classe: 'tapete', ic: 'tap', desc: 'Extraímos a terra e a poeira presas na trama.', nome: 'Tapete', img: 'tapete', frase: 'meu tapete', alt: 'Tapete claro meio enrolado' },
  { classe: 'carro', ic: 'car', desc: 'Bancos, teto, portas e carpete, até depois de chuva.', nome: 'Banco de carro', img: 'carro', frase: 'os bancos do meu carro', alt: 'Bancos de tecido de um carro' }
];
const TRABALHOS = [
  { img: 't-caneta', id: 'DhLuX51Ruao', titulo: 'Tinta de caneta', texto: 'Dois sofás claros, mais de 5 metros. Saiu mais de 90% da mancha.', alt: 'Assento de sofá claro com manchas de tinta' },
  { img: 't-oleo', id: 'DhRFeYei6Rl', titulo: 'Oleosidade alta', texto: 'Retrátil de 3 lugares, na casa do Cookie, o cachorro da família.', alt: 'Sofá retrátil marrom' },
  { img: 't-colchao', id: 'DhGYJDKB68i', titulo: 'Colchão queen', texto: 'Quase novo, mas manchado. Tratamento completo com germicida.', alt: 'Colchão claro com partes amareladas' },
  { img: 't-cadeiras', id: 'DhQCgloxovO', titulo: 'Seis cadeiras', texto: 'Assento, encosto e braços. Todos os pontos de mancha saíram.', alt: 'Cadeira de jantar de tecido claro e madeira' },
  { img: 't-sitio', id: 'DhLoFNMR5EA', titulo: 'Veio do sítio', texto: 'Três metros de tecido claro com terra vermelha e poeira.', alt: 'Sofá retrátil de tecido claro' },
  { img: 't-anos80', id: 'Dg1S6FpxWGo', titulo: 'Clássico dos anos 80', texto: 'De família, reformado e com marcas de patinhas.', alt: 'Sofá antigo com encosto capitonê' }
];
const ITENS = ['Sofá', 'Colchão', 'Cadeira', 'Poltrona', 'Tapete', 'Banco de carro'];
const PLURAL = { 'Sofá': 'sofás', 'Colchão': 'colchões', 'Cadeira': 'cadeiras', 'Poltrona': 'poltronas', 'Tapete': 'tapetes', 'Banco de carro': 'bancos de carro' };

$('.estrelas').innerHTML = icone('star').repeat(5);
$('#pecas').innerHTML = PECAS.map(p => `<a class="${p.classe}" href="${zap(`Olá, Sidinei! Vi o site da Top Clean e quero um orçamento para higienizar ${p.frase}.`)}" aria-label="Pedir preço no WhatsApp: ${p.nome}"><img src="assets/img/${p.img}.webp" alt="${p.alt}" loading="lazy"><span><b>${icone(p.ic)}</b>${p.nome}</span><p>${p.desc}</p><i>${icone('wa')}</i></a>`).join('');
$('#trilho').innerHTML = TRABALHOS.map(t => `<li><a href="https://www.instagram.com/reel/${t.id}/"><div class="q"><img src="assets/img/${t.img}.webp" width="360" height="450" alt="${t.alt}" loading="lazy"></div><h3>${t.titulo}</h3><p>${t.texto}</p><b>Ver o vídeo ${icone('arr')}</b></a></li>`).join('');

// Trabalhos: a dobra prende na tela e a rolagem da página passa os vídeos de lado.
// Só solta para a próxima dobra depois do último.
{
  const sec = $('#trabalhos'), prende = $('.prende', sec), tr = $('#trilho'), barra = $('#avanco');
  const cards = [...tr.children];
  const RITMO = 1.25; // quanto rolar para cada pixel de lado; maior = passa mais devagar
  const PAUSA = .35;  // no fim, segura o último vídeo por esta fração da altura da tela
  let preso = false, curso = 0;

  const topo = () => parseFloat(getComputedStyle(prende).top) || 0;
  const mede = () => {
    preso = !calmo && innerHeight >= 520;
    sec.classList.toggle('preso', preso);
    sec.style.height = tr.style.transform = '';
    if (!preso) return;
    const borda = parseFloat(getComputedStyle(sec).paddingLeft);
    curso = Math.max(0, tr.getBoundingClientRect().right - (sec.clientWidth - borda));
    sec.style.height = prende.offsetHeight + curso * RITMO + (curso && innerHeight * PAUSA) + 'px';
    move();
  };
  const move = () => {
    if (!preso) return;
    const p = curso ? Math.min(1, Math.max(0, (topo() - sec.getBoundingClientRect().top) / (curso * RITMO))) : 1;
    tr.style.transform = `translate3d(${-p * curso}px,0,0)`;
    barra.style.transform = `scaleX(${p})`;
  };
  const passo = () => cards[1].offsetLeft - cards[0].offsetLeft;
  const vaiPara = x => {
    const y = scrollY + sec.getBoundingClientRect().top - topo() + Math.min(curso, Math.max(0, x)) * RITMO;
    scrollTo({ top: y, behavior: 'smooth' });
  };
  const anda = d => {
    if (!preso) return tr.scrollBy({ left: d * passo(), behavior: calmo ? 'auto' : 'smooth' });
    const x = -new DOMMatrix(getComputedStyle(tr).transform).m41;
    vaiPara((Math.round(x / passo()) + d) * passo());
  };
  addEventListener('scroll', move, { passive: true });
  new ResizeObserver(mede).observe(document.documentElement);
  addEventListener('resize', mede);
  document.fonts?.ready.then(mede);

  sec.querySelectorAll('[data-ir]').forEach(b => b.onclick = () => anda(+b.dataset.ir));
  tr.addEventListener('keydown', e => {
    const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
    if (d) { e.preventDefault(); anda(d); }
  });
  // Tab nos links leva o vídeo focado para a tela
  tr.addEventListener('focusin', e => {
    const li = e.target.closest('li');
    if (preso && li && e.target.matches(':focus-visible')) vaiPara(li.offsetLeft - cards[0].offsetLeft);
  });
  // No celular, arrastar de lado também passa
  let x0 = 0, y0 = 0;
  tr.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
  tr.addEventListener('touchend', e => {
    const dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
    if (preso && Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) anda(dx < 0 ? 1 : -1);
  }, { passive: true });
  mede();
}

// Antes e depois: fotos do Instagram, já alinhadas uma sobre a outra
{
  const PARES = [
    { img: 'papai', classe: 'alto', titulo: 'Poltrona do papai', texto: 'Crosta de sujeira e cheiro de cigarro. Precisou de duas etapas.' },
    { img: 'marrom', titulo: 'Sofá com anos de uso', texto: 'Nunca tinha passado por uma higienização.' },
    { img: 'vermelho', titulo: 'Sofá vermelho', texto: 'O tecido estava opaco. A cor voltou a aparecer.' },
    { img: 'puff', classe: 'alto dir', titulo: 'Puff amarelo', texto: 'Slime, manchas e sujeira do dia a dia.' },
    { img: 'cadeiras', titulo: 'Cadeiras de jantar', texto: 'Manchas de gordura e de líquido no assento.' },
    { img: 'colchao', titulo: 'Colchão queen', texto: 'Manchas, odor e bolinhas no tecido.' }
  ];
  const caixa = $('#pares');
  caixa.innerHTML = PARES.map(p => `<figure class="${p.classe || ''}"><div class="par">
    <div class="depois"><img src="assets/img/ad-${p.img}-d.webp" alt="${p.titulo} depois da limpeza" loading="lazy"><span>Depois</span></div>
    <div class="antes"><img src="assets/img/ad-${p.img}-a.webp" alt="${p.titulo} antes da limpeza" loading="lazy"><span>Antes</span></div>
    <i></i><input type="range" min="0" max="100" value="50" aria-label="Comparar antes e depois: ${p.titulo}"></div>
    <figcaption><h3>${p.titulo}</h3><p>${p.texto}</p></figcaption></figure>`).join('');

  // Ao entrar na tela, a linha corre uma vez até o meio e mostra que dá para arrastar
  const olho = calmo ? null : new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.remove('espera'); olho.unobserve(e.target); }
  }), { threshold: .5 });

  caixa.querySelectorAll('.par').forEach(par => {
    const faixa = $('input', par);
    const poe = v => { faixa.value = v; par.style.setProperty('--p', v + '%'); };
    const segue = e => {
      const r = par.getBoundingClientRect();
      par.classList.remove('espera');
      par.classList.add('arrasta');
      poe(Math.min(100, Math.max(0, (e.clientX - r.left) / r.width * 100)));
    };
    let ativo = false, x0 = 0, y0 = 0;
    par.addEventListener('pointerdown', e => {
      if (e.button) return;
      ativo = e.pointerType === 'mouse';
      x0 = e.clientX; y0 = e.clientY;
      par.setPointerCapture(e.pointerId);
      if (ativo) segue(e);
    });
    par.addEventListener('pointermove', e => {
      // No toque, só segue depois de um gesto claramente de lado: o vertical é rolagem da página
      if (e.pointerType !== 'mouse' && Math.abs(e.clientX - x0) > 6 && Math.abs(e.clientX - x0) > Math.abs(e.clientY - y0)) ativo = true;
      if (ativo) segue(e);
    });
    par.addEventListener('click', e => e.target !== faixa && segue(e));
    ['pointerup', 'pointercancel'].forEach(t => par.addEventListener(t, () => { ativo = false; }));
    faixa.addEventListener('input', () => { par.classList.remove('espera'); par.classList.add('arrasta'); poe(faixa.value); });
    if (olho) { par.classList.add('espera'); olho.observe(par); }
  });
}

// Como funciona em 3D: a rolagem leva a peça pelas quatro etapas.
// assets/cena3d.js só é baixado perto da dobra; sem WebGL fica a foto do bico.
{
  const caixa = $('#cena'), tela = $('canvas', caixa), etapas = [...document.querySelectorAll('.texto dl > div')];
  const estreita = matchMedia('(max-width:860px)');
  const solta = matchMedia('(max-width:860px) and (max-height:620px)'); // celular deitado: a peça não fica presa
  let cena, peca = 'poltrona', roda = 0, visivel = false;

  // Etapa contínua (0 a 4): onde a linha de leitura cruza a lista
  const onde = () => {
    if (solta.matches) return 4 * (innerHeight + caixa.offsetHeight - caixa.getBoundingClientRect().bottom) / (caixa.offsetHeight + innerHeight * .25);
    const y = innerHeight * (estreita.matches ? .8 : .66);
    const t = etapas.map(e => e.getBoundingClientRect().top);
    t.push(t[3] + Math.max(t[3] - t[2], 1));
    if (y <= t[0]) return 0;
    for (let i = 0; i < 4; i++) if (y < t[i + 1]) return i + (y - t[i]) / (t[i + 1] - t[i]);
    return 4;
  };
  const marca = v => etapas.forEach((e, i) => e.classList.toggle('ativa', i === Math.min(3, Math.floor(v))));
  const mede = () => cena?.tamanho(caixa.clientWidth, caixa.clientHeight);
  const laco = ms => {
    if (!visivel) { roda = 0; return; }
    const v = onde(); caixa.closest('.processo').classList.toggle('viva', !solta.matches); marca(v); cena.vai(v); cena.anima(ms);
    roda = requestAnimationFrame(laco);
  };
  const liga = () => {
    try { cena = Cena3D(tela); } catch { return; }
    cena.peca(peca); mede();
    caixa.classList.add('pronta');
    new ResizeObserver(mede).observe(caixa);
    if (calmo) { cena.vai(3.5); cena.ja(); return; } // parado no meio da limpeza
    new IntersectionObserver(([e]) => {
      visivel = e.isIntersecting;
      if (visivel && !roda) roda = requestAnimationFrame(laco);
    }).observe(caixa);
  };
  new IntersectionObserver(([e], o) => {
    if (!e.isIntersecting) return;
    o.disconnect();
    const s = document.createElement('script');
    s.src = 'assets/cena3d.js'; s.onload = liga;
    document.head.append(s);
  }, { rootMargin: '1200px' }).observe(caixa);

  caixa.querySelectorAll('[data-peca]').forEach(b => b.onclick = () => {
    peca = b.dataset.peca;
    caixa.querySelectorAll('[data-peca]').forEach(o => o.setAttribute('aria-pressed', o === b));
    cena.peca(peca);
    if (calmo) cena.ja();
  });
  // Arrastar gira a peça; ela volta sozinha
  let px = null;
  tela.addEventListener('pointerdown', e => { if (cena && !calmo) { px = e.clientX; cena.segura = true; tela.setPointerCapture(e.pointerId); } });
  tela.addEventListener('pointermove', e => { if (px !== null) { cena.gira((e.clientX - px) * .008); px = e.clientX; } });
  ['pointerup', 'pointercancel'].forEach(t => tela.addEventListener(t, () => { px = null; if (cena) cena.segura = false; }));
}

// Orçamento: monta a mensagem conforme a pessoa marca as peças
{
  const qtd = Object.fromEntries(ITENS.map(i => [i, 0]));
  const lista = $('#contas'), msg = $('#msg'), local = $('#local'), obs = $('#obs');
  lista.innerHTML = ITENS.map(i => `<li data-i="${i}"><span>${i}</span><button type="button" data-d="-1" aria-label="Tirar ${i}">${icone('menos')}</button><output>0</output><button type="button" data-d="1" aria-label="Somar ${i}">${icone('mais')}</button></li>`).join('');
  const atualiza = () => {
    for (const li of lista.children) {
      const n = qtd[li.dataset.i];
      li.classList.toggle('on', n > 0);
      $('output', li).textContent = n;
      $('[data-d="-1"]', li).disabled = n === 0;
    }
    const pecas = ITENS.filter(i => qtd[i]).map(i => `${qtd[i]} ${qtd[i] > 1 ? PLURAL[i] : i.toLowerCase()}`);
    const linhas = ['Olá, Sidinei! Vi o site da Top Clean e quero um orçamento.'];
    if (pecas.length) linhas.push('Peças: ' + pecas.join(', '));
    if (local.value.trim()) linhas.push('Local: ' + local.value.trim());
    if (obs.value.trim()) linhas.push('Detalhes: ' + obs.value.trim());
    msg.textContent = linhas.join('\n');
    $('#enviar').href = zap(linhas.join('\n'));
  };
  lista.addEventListener('click', e => {
    const b = e.target.closest('button');
    if (!b) return;
    const i = b.closest('li').dataset.i;
    qtd[i] = Math.min(20, Math.max(0, qtd[i] + +b.dataset.d));
    atualiza();
  });
  local.oninput = obs.oninput = atualiza;
  atualiza();
}

// Sofá: a sujeira é um canvas por cima da foto limpa; o bico apaga por onde passa
{
  const area = $('#sofa'), cv = $('#sujeira'), bico = $('#bico'), botao = $('#limpar');
  const g = cv.getContext('2d'), W = cv.width, H = cv.height;
  const suja = new Image();
  const COLS = 30, LINS = 12;
  let feitas = new Set(), ant = null, quadro = 0, limpo = false, pronto = false;

  const raio = () => innerWidth < 760 ? 105 : 78;
  const poeBico = (x, y) => {
    const k = area.clientWidth / W, l = bico.offsetWidth;
    bico.style.transform = `translate(${x * k - l / 2}px,${y * k - l * .22}px) rotate(-8deg)`;
    bico.style.opacity = 1;
  };
  const passa = (x, y) => {
    const r = raio(), de = ant || [x, y];
    const passos = Math.max(1, Math.ceil(Math.hypot(x - de[0], y - de[1]) / (r / 5)));
    g.globalCompositeOperation = 'destination-out';
    for (let i = 1; i <= passos; i++) {
      const px = de[0] + (x - de[0]) * i / passos, py = de[1] + (y - de[1]) * i / passos;
      const d = g.createRadialGradient(px, py, r * .45, px, py, r);
      d.addColorStop(0, 'rgba(0,0,0,.75)');
      d.addColorStop(1, 'rgba(0,0,0,0)');
      g.fillStyle = d;
      g.fillRect(px - r, py - r, 2 * r, 2 * r);
      const cx = W / COLS, cy = H / LINS, rr = r * .75;
      for (let c = Math.max(0, Math.floor((px - rr) / cx)); c <= Math.min(COLS - 1, (px + rr) / cx); c++)
        for (let l = Math.max(0, Math.floor((py - rr) / cy)); l <= Math.min(LINS - 1, (py + rr) / cy); l++)
          feitas.add(c + l * COLS);
    }
    ant = [x, y];
    if (!limpo && feitas.size > COLS * LINS * .72) termina();
  };
  const rotulo = () => botao.textContent = limpo ? 'Sujar de novo' : 'Limpar tudo';
  const termina = () => {
    limpo = true;
    cv.style.transition = calmo ? 'none' : 'opacity .7s';
    cv.style.opacity = 0;
    bico.style.opacity = 0;
    rotulo();
  };
  const suja_ = () => {
    cancelAnimationFrame(quadro);
    limpo = false; feitas = new Set(); ant = null;
    g.globalCompositeOperation = 'source-over';
    g.clearRect(0, 0, W, H);
    g.drawImage(suja, 0, 0, W, H);
    cv.style.transition = 'none';
    cv.style.opacity = 1;
    rotulo();
  };
  // Passada de demonstração: mostra o que dá para fazer, sem precisar de instrução
  const percorre = (pontos, ms) => {
    const t0 = performance.now();
    ant = null;
    const anda = t => {
      const p = Math.min(1, (t - t0) / ms), e = p < .5 ? 2 * p * p : 1 - (-2 * p + 2) ** 2 / 2;
      const f = e * (pontos.length - 1), i = Math.min(pontos.length - 2, Math.floor(f)), r = f - i;
      const x = pontos[i][0] + (pontos[i + 1][0] - pontos[i][0]) * r;
      const y = pontos[i][1] + (pontos[i + 1][1] - pontos[i][1]) * r;
      passa(x, y);
      if (limpo) return;
      poeBico(x, y);
      if (p < 1) quadro = requestAnimationFrame(anda); else ant = null;
    };
    quadro = requestAnimationFrame(anda);
  };
  const ponto = e => {
    const b = area.getBoundingClientRect();
    return [(e.clientX - b.left) / b.width * W, (e.clientY - b.top) / b.height * H];
  };
  area.addEventListener('pointermove', e => {
    if (!pronto || limpo || (e.pointerType !== 'mouse' && !e.pressure)) return;
    cancelAnimationFrame(quadro);
    const p = ponto(e);
    passa(...p);
    if (!limpo) poeBico(...p);
  });
  area.addEventListener('pointerdown', e => {
    if (!pronto || limpo) return;
    cancelAnimationFrame(quadro);
    ant = null;
    const p = ponto(e);
    passa(...p);
    poeBico(...p);
  });
  area.addEventListener('pointerleave', () => ant = null);
  botao.addEventListener('click', () => {
    if (!pronto) return;
    if (limpo) return suja_();
    if (calmo) return termina();
    cancelAnimationFrame(quadro);
    const z = [];
    for (let l = 0; l < 5; l++) z.push([l % 2 ? W - 40 : 40, 60 + l * 108], [l % 2 ? 40 : W - 40, 60 + l * 108]);
    percorre(z, 2600);
  });
  suja.onload = () => {
    pronto = true;
    suja_();
    const demo = [[720, 60], [760, 150], [700, 250], [560, 330], [760, 340], [900, 300]];
    if (calmo) { demo.forEach(p => passa(...p)); poeBico(...demo.at(-1)); }
    else setTimeout(() => { if (!feitas.size) percorre(demo, 2200); }, 1300);
  };
  suja.src = 'assets/img/sofa-sujo.webp';
}
