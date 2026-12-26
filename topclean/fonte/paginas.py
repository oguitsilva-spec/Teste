"""Gera as páginas de serviço e o sitemap.xml. Edite os textos aqui e rode: python3 fonte/paginas.py"""
import html, json, os, re, datetime
from urllib.parse import quote
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U = 'https://www.topcleanbotucatu.com.br/'
VERSAO = '3'  # mude quando alterar css ou js, para o navegador baixar de novo
MAPA = 'https://maps.google.com/?cid=4991006590864215279'
QUANTO = 'Depende {de}. Mande uma foto pelo WhatsApp (14) 99744-6971 e o Sidinei passa o orçamento antes de marcar.'
LUGAR = ('Atende fora de Botucatu?', 'Atendemos Botucatu e região. Diga sua cidade no WhatsApp para confirmarmos a visita.')

P = [
 dict(slug='higienizacao-de-sofa', curto='Sofá', tipo='Higienização de sofá', titulo='Higienização de Sofá em Botucatu SP | Top Clean',
  desc='Higienização de sofá retrátil, fixo ou de canto em Botucatu e região. Tratamos mancha, oleosidade e cheiro de pet. Nota 5,0 no Google. Orçamento no WhatsApp.',
  h1='Higienização de sofá em Botucatu', img='cenario', alt='Sofá creme de três lugares limpo', frase='meu sofá',
  abre='A Top Clean higieniza sofás retráteis, fixos e de canto na sua casa, em Botucatu e região. O tecido recebe flotador para soltar a gordura, produto próprio em cada mancha e germicida. Depois a extratora puxa a água com a sujeira.',
  h2='O que mais aparece nos sofás', itens=[
   ('Oleosidade do corpo', 'Fica nos braços, no encosto e no assento, e pode deixar o tecido até brilhando. Nos casos fortes, usamos também desincrustante e repetimos etapas.'),
   ('Tinta de caneta', 'Tem tratamento específico. O resultado depende do tecido e do tempo da mancha, e avisamos antes o que dá para esperar.'),
   ('Terra e poeira', 'Aparecem mais em tecido claro. A poeira que não se vê sai na extração e surpreende muita gente.'),
   ('Pet em casa', 'Marcas de patinhas e odor fazem parte da rotina. Conte no orçamento para o tratamento já ir preparado.')],
  par=('marrom', 'Sofá marrom com anos de uso'), casos=[
   ('DhLuX51Ruao', 'Tinta de caneta em tecido claro', 'Dois sofás retráteis, mais de 5 metros. Mais de 90% da mancha saiu e o resto clareou.'),
   ('DhRFeYei6Rl', 'Retrátil marrom com muita oleosidade', 'Três lugares, em uma casa com cachorro. Flotador, alvejante e germicida deixaram o tecido solto e macio.'),
   ('DhLoFNMR5EA', 'Sofá que veio do sítio', 'Cerca de 3 metros de tecido claro com manchas de terra vermelha e poeira.'),
   ('DemZy7FkUa4', 'Conjunto vermelho sem brilho', 'Sofás de 2 e 3 lugares com o tecido opaco. A cor voltou a aparecer.')],
  fala=('Tinha uma mancha antiga, e me surpreendeu, saiu tudo e ficaram parecendo novos.', 'Elmi A., sofá e poltronas'), faq=[
   ('Quanto custa a higienização de sofá em Botucatu?', QUANTO.format(de='do tamanho do sofá, do tecido e do estado das manchas')),
   ('Quanto tempo o sofá demora para secar?', 'Varia com o tecido, o tamanho e o clima. Uma cliente contou no Google que o sofá dela, limpo no fim da tarde, estava seco no dia seguinte.'),
   ('Toda mancha de sofá sai?', 'Nem sempre 100%. Quanto mais recente a mancha, melhor o resultado. Olhamos a foto e avisamos antes de começar.'), LUGAR]),
 dict(slug='higienizacao-de-colchao', curto='Colchão', tipo='Higienização de colchão', titulo='Higienização de Colchão em Botucatu SP | Top Clean',
  desc='Higienização de colchão solteiro, casal e queen em Botucatu e região. Tratamos manchas amareladas, cheiro de xixi e bolinhas, com germicida. Peça orçamento.',
  h1='Higienização de colchão em Botucatu', img='colchao', alt='Colchão branco limpo em pé', frase='meu colchão',
  abre='A Top Clean limpa colchões de solteiro, casal e queen na sua casa, em Botucatu e região. Tratamos manchas amareladas, odor de xixi e bolinhas no tecido, aplicamos germicida e retiramos a umidade suja com a extratora.',
  h2='O que dá para resolver no colchão', itens=[
   ('Mancha amarelada', 'Vem de suor e outros líquidos do uso diário. Leva flotador e alvejante próprio para o tecido.'),
   ('Cheiro de xixi', 'De criança, adulto ou pet. Além da mancha, o odor precisa de neutralizador.'),
   ('Bolinhas no tecido', 'São retiradas do tecido no mesmo atendimento.'),
   ('Colchão antigo', 'Dá para limpar, mas rasgos e desgaste continuam lá. Dizemos com franqueza se vale a pena.')],
  par=('colchao', 'Colchão queen com manchas, odor e bolinhas'), casos=[
   ('Daw--YJHMVo', 'Xixi de criança', 'Manchas amareladas e odor eliminados no mesmo atendimento.'),
   ('DeNPTGViTcb', 'Queen com manchas e bolinhas', 'Manchas diversas, urina e tecido cheio de bolinhas. Limpeza profunda e remoção completa das bolinhas.'),
   ('DhGYJDKB68i', 'Queen com box, quase novo', 'Bem conservado, mas manchado. Flotador, alvejante e germicida.'),
   ('Dc7CC61kSJV', 'Solteiro com anos de uso', 'Muita sujeira e até alguns rasgos. As manchas foram tratadas e o tecido ficou bem mais agradável.')],
  fala=('Meu colchão ficou novo de novo. Preço justo, pontualidade e transparência.', 'J. Denadai, colchão'), faq=[
   ('Quanto custa higienizar um colchão em Botucatu?', QUANTO.format(de='do tamanho do colchão e do tipo de mancha')),
   ('Tira cheiro de xixi do colchão?', 'Sim, é um dos pedidos mais comuns. Tratamos a mancha e usamos neutralizador de odores. Avise no orçamento se é recente ou antigo.'),
   ('Posso dormir no colchão no mesmo dia?', 'Só depois de seco por completo. O tempo muda com o colchão e o clima, então marcar para a manhã ajuda.'), LUGAR]),
 dict(slug='limpeza-de-cadeiras-e-poltronas', curto='Cadeiras e poltronas', tipo='Limpeza de cadeiras e poltronas', titulo='Limpeza de Cadeiras e Poltronas em Botucatu | Top Clean',
  desc='Limpeza de cadeira de jantar, poltrona, poltrona do papai e puff em Botucatu e região. Gordura, líquidos, slime e cheiro de cigarro. Orçamento no WhatsApp.',
  h1='Limpeza de cadeiras e poltronas em Botucatu', img='poltrona', alt='Poltrona azul-marinho', frase='minhas cadeiras ou poltronas',
  abre='A Top Clean limpa cadeiras de jantar, poltronas, poltronas do papai e puffs na sua casa, em Botucatu e região. Assento, encosto e braços de tecido recebem o tratamento completo, uma peça por vez.',
  h2='O que costuma incomodar', itens=[
   ('Respingo de comida e líquido', 'É o clássico da cadeira de jantar. Cada ponto é tratado antes da extração.'),
   ('Braço engordurado', 'Na poltrona, a oleosidade se junta onde a mão e a cabeça apoiam. Pode pedir mais de uma etapa.'),
   ('Cheiro de cigarro', 'Impregna no tecido e na espuma. Usamos bactericida e germicida junto com a limpeza.'),
   ('Slime e brincadeira', 'Puff de criança também tem jeito, com produto adequado ao tecido.')],
  par=('cadeiras', 'Cadeira de jantar com gordura e líquido no assento'), casos=[
   ('DhQCgloxovO', 'Seis cadeiras de jantar', 'Assento, encosto e braços de tecido claro. Todos os pontos de mancha saíram.'),
   ('Df5epDpCv0T', 'Poltrona do papai', 'Braços com crosta de sujeira e odor forte de cigarro. Precisou de duas etapas completas.'),
   ('Dbl-5mBEQvl', 'Poltrona azul-escura', 'As manchas saíram e a cor intensa voltou. Quatro cadeiras entraram no mesmo atendimento.'),
   ('Dbc8gYIkcfJ', 'Puffs com slime', 'Slime, manchas e sujeira do dia a dia retirados do tecido.')],
  fala=('Muito prestativo, pontual, e esclarece todas as dúvidas e mostra até os produtos que utiliza na limpeza.', 'Nilza G., avaliação no Google'), faq=[
   ('Quanto custa limpar cadeiras de jantar em Botucatu?', QUANTO.format(de='da quantidade de cadeiras e das partes que têm tecido')),
   ('As cadeiras secam rápido?', 'Costumam secar antes do sofá, porque têm menos espuma. Uma cliente contou no Google que as dela já estavam praticamente secas no fim do serviço.'),
   ('Dá para limpar sofá e cadeiras no mesmo dia?', 'Sim. Marque todas as peças no orçamento para o Sidinei reservar o tempo certo.'), LUGAR]),
 dict(slug='limpeza-de-tapete', curto='Tapete', tipo='Limpeza de tapete', titulo='Limpeza de Tapete em Botucatu SP | Top Clean',
  desc='Limpeza e higienização de tapete em Botucatu e região. Extraímos terra e poeira, tratamos xixi de gato e cachorro e neutralizamos odores. Peça orçamento.',
  h1='Limpeza de tapete em Botucatu', img='tapete', alt='Tapete claro meio enrolado', frase='meu tapete',
  abre='A Top Clean higieniza tapetes de sala e de quarto em Botucatu e região. A extração tira a terra e a poeira presas na trama, que o aspirador comum não alcança. Quando há pet, entram germicida e neutralizador de odores.',
  h2='O que um tapete guarda', itens=[
   ('Terra e poeira', 'O tapete fica no chão e segura o que vem no sapato. Boa parte fica no fundo da trama.'),
   ('Xixi de gato e cachorro', 'Pede produto com ação germicida e neutralizador, não só perfume por cima.'),
   ('Marcas do dia a dia', 'Mesmo com pouca sujeira aparente, a limpeza devolve a cor.')],
  par=None, casos=[
   ('Dd44p0IxS5-', 'Tapete marrom de 3 x 2 m', 'Pouca sujeira e suspeita de xixi de gato. Germicida, bactericida e neutralizador, e saiu embalado para entrega.'),
   ('DarHywysQtM', 'Tapete de 2 x 2,5 m', 'Higienização profunda para tirar sujeira e odores.'),
   ('DemZTofxZ6o', 'Tapete de sala com muita terra', 'A extração tirou bastante terra e poeira acumuladas.')],
  fala=('Meu tapete voltou renovado. Atendimento pontual, entrega rápida, preço justo.', 'Silvia R., tapete'), faq=[
   ('Quanto custa lavar tapete em Botucatu?', QUANTO.format(de='da medida, do material e do estado do tapete')),
   ('A limpeza é feita em casa ou o tapete é retirado?', 'Depende do tapete. Mande a medida e uma foto no WhatsApp, e combinamos a melhor forma para o seu.'),
   ('Tira cheiro de xixi de gato do tapete?', 'Tratamos com germicida, bactericida e neutralizador de odores. Avise no orçamento onde foi e há quanto tempo.'), LUGAR]),
 dict(slug='higienizacao-de-banco-de-carro', curto='Banco de carro', tipo='Higienização interna de carro', titulo='Higienização de Banco de Carro em Botucatu | Top Clean',
  desc='Higienização interna de carro em Botucatu e região: bancos, teto, portas, carpete e porta-malas. Também para carro que pegou chuva. Orçamento no WhatsApp.',
  h1='Higienização de banco de carro em Botucatu', img='carro', alt='Bancos de tecido no interior de um carro', frase='os bancos do meu carro',
  abre='A Top Clean faz a higienização interna de carros em Botucatu e região: bancos, teto, laterais das portas, carpete e porta-malas. Atendemos desde sujeira do dia a dia até carro que tomou chuva por dentro.',
  h2='O que entra na limpeza', itens=[
   ('Bancos de tecido', 'Dianteiros e traseiros, com tratamento das manchas e extração.'),
   ('Teto, portas e carpete', 'Partes que seguram poeira e odor e costumam ser esquecidas.'),
   ('Porta-malas', 'Aspiração, limpeza e retirada de água, se houver.'),
   ('Painel e plásticos', 'Limpeza e revitalização de plástico ressecado ou desbotado. Combine no orçamento.')],
  par=None, casos=[
   ('De7-gtusVQZ', 'Carro que pegou chuva por dentro', 'Bancos, painel, assoalho e porta-malas molhados. Retiramos a água e tratamos o odor.'),
   ('DgG80BrxInl', 'Sorvete, pipoca e salgadinho', 'Bancos, portas, carpete e porta-malas limpos, além do painel e dos plásticos.'),
   ('DZ8X3hskf7S', 'Interior completo', 'Estofados, carpete e painel no mesmo serviço.')],
  fala=None, faq=[
   ('Quanto custa higienizar banco de carro em Botucatu?', QUANTO.format(de='do modelo do carro, do estado dos bancos e do que mais vai ser limpo')),
   ('Entrou água da chuva no carro. O que eu faço?', 'Chame o quanto antes. Água parada no carpete e na espuma causa mau cheiro. Enquanto isso, deixe o carro aberto em local coberto e ventilado.'),
   ('Onde o serviço é feito?', 'Combinamos o local pelo WhatsApp, de acordo com o carro e o tipo de limpeza.'), LUGAR]),
]
PASSOS = [('lupa', 'Avaliar', 'Você manda uma foto e recebe o orçamento.'), ('espuma', 'Soltar', 'O flotador desprende gordura e sujeira das fibras.'), ('spray', 'Tratar', 'Cada mancha recebe produto próprio. O germicida vem junto.'), ('vento', 'Extrair', 'A máquina puxa a água com a sujeira.')]

def zap(p): return 'https://wa.me/5514997446971?text=' + quote(f"Olá, Sidinei! Vi o site da Top Clean e quero um orçamento para higienizar {p['frase']}.")
ic = lambda n: f'<svg aria-hidden="true"><use href="#i-{n}"/></svg>'

def pagina(p, sprite, rodape):
    url = U + p['slug'] + '/'
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Service', '@id': url + '#servico', 'name': p['h1'], 'serviceType': p['tipo'], 'description': p['abre'], 'url': url, 'image': U + f"assets/img/{p['img']}.webp",
         'provider': {'@type': 'LocalBusiness', '@id': U + '#empresa', 'name': 'Top Clean Btu', 'telephone': '+55 14 99744-6971', 'url': U, 'image': U + 'assets/img/og.jpg', 'address': {'@type': 'PostalAddress', 'addressLocality': 'Botucatu', 'addressRegion': 'SP', 'addressCountry': 'BR'}},
         'areaServed': {'@type': 'City', 'name': 'Botucatu', 'containedInPlace': {'@type': 'State', 'name': 'São Paulo'}}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Início', 'item': U}, {'@type': 'ListItem', 'position': 2, 'name': p['tipo'], 'item': url}]}]}
    par = ''
    if p['par']:
        n, leg = p['par']
        par = f'''
<section class="lado" aria-labelledby="t-lado">
  <h2 id="t-lado">Antes e depois</h2>
  <div class="dupla">
    <figure><img src="../assets/img/ad-{n}-a.webp" alt="{leg}, antes da limpeza" loading="lazy" width="980" height="384"><figcaption>Antes</figcaption></figure>
    <figure><img src="../assets/img/ad-{n}-d.webp" alt="{leg}, depois da limpeza" loading="lazy" width="980" height="384"><figcaption>Depois</figcaption></figure>
  </div>
  <p class="intro">{leg}. <a href="../#antes-e-depois">Compare outras peças</a></p>
</section>'''
    fala = f'''
    <blockquote><p>“{p['fala'][0]}”</p><footer>{p['fala'][1]}</footer></blockquote>''' if p['fala'] else ''
    outros = ''.join(f'<li><a href="../{o["slug"]}/">{o["tipo"]}</a></li>' for o in P if o is not p)
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{p['titulo']}</title>
<meta name="description" content="{html.escape(p['desc'])}">
<meta name="theme-color" content="#FFF3CD">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Top Clean Botucatu">
<meta property="og:title" content="{p['h1']}">
<meta property="og:description" content="{html.escape(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{U}assets/img/og.jpg">
<link rel="icon" href="../assets/img/icone.png" type="image/png" sizes="192x192">
<link rel="preload" href="../assets/fonts/gabarito-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/style.css?v={VERSAO}">
<link rel="stylesheet" href="../assets/pagina.css?v={VERSAO}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="pag">
{sprite}
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="topo">
  <a class="marca" href="../"><img src="../assets/img/logo-p.webp" width="52" height="52" alt=""><span>Top Clean <small>Botucatu</small></span></a>
  <nav aria-label="Principal">
    <a href="../#servicos">Serviços</a>
    <a href="../#trabalhos">Trabalhos</a>
    <a href="../#antes-e-depois">Antes e depois</a>
    <a href="../#processo">Como funciona</a>
    <a href="../#duvidas">Dúvidas</a>
  </nav>
  <a class="btn marinho" href="{zap(p)}">Pedir orçamento</a>
</header>
<main id="conteudo">
<section class="capa">
  <div>
    <nav class="trilha" aria-label="Você está em"><a href="../">Início</a> <span aria-hidden="true">/</span> <span aria-current="page">{p['tipo']}</span></nav>
    <h1>{p['h1']}</h1>
    <p>{p['abre']}</p>
    <div class="acoes"><a class="btn creme" href="{zap(p)}">{ic('wa')}Pedir orçamento</a><a class="btn linha" href="tel:+5514997446971">(14) 99744-6971</a></div>
    <p class="selo"><a href="{MAPA}" rel="noopener">Nota 5,0 em 43 avaliações no Google</a></p>
  </div>
  <img src="../assets/img/{p['img']}.webp" alt="{p['alt']}" width="1024" height="1024" fetchpriority="high">
</section>
<section class="tratar" aria-labelledby="t-trat">
  <h2 id="t-trat">{p['h2']}</h2>
  <dl>{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in p['itens'])}</dl>
</section>{par}
<section class="etapas" aria-labelledby="t-et">
  <h2 id="t-et">Como a limpeza é feita</h2>
  <ol>{''.join(f'<li>{ic(i)}<h3>{a}</h3><p>{b}</p></li>' for i, a, b in PASSOS)}</ol>
  <a class="seta" href="../#processo">Ver a limpeza em 3D {ic('arr')}</a>
</section>
<section class="casos" aria-labelledby="t-cas">
  <div>
    <h2 id="t-cas">Atendimentos reais</h2>{fala}
  </div>
  <ul>{''.join(f'<li><h3>{a}</h3><p>{b}</p><a class="seta" href="https://www.instagram.com/p/{i}/" rel="noopener" aria-label="Ver no Instagram: {a}">Ver no Instagram {ic("arr")}</a></li>' for i, a, b in p['casos'])}</ul>
</section>
<section class="duvidas" aria-labelledby="t-duv">
  <h2 id="t-duv">Perguntas comuns</h2>
  <div class="lista">{''.join(f'<details{" open" if n == 0 else ""}><summary>{a}</summary><p>{b}</p></details>' for n, (a, b) in enumerate(p['faq']))}</div>
</section>
<section class="outros" aria-labelledby="t-out">
  <h2 id="t-out">Tem mais alguma peça?</h2>
  <ul>{outros}</ul>
</section>
</main>
{rodape}
</body>
</html>
'''

home = open(f'{RAIZ}/index.html', encoding='utf-8').read()
sprite = re.search(r'<svg width="0".*?</svg>(?=\s*<a class="pular")', home, re.S)[0]
rodape = re.search(r'<footer class="rodape">.*?</footer>\s*(?=<script)', home, re.S)[0].strip()
rodape = re.sub(r'<p class="legal">.*?</p>', '<p class="legal">As fotos de antes e depois são de atendimentos da Top Clean. As demais imagens são ilustrativas.</p>', rodape, flags=re.S)
rodape = re.sub(r'href="(?!https?:|mailto:|tel:|#)', 'href="../', rodape)
for p in P:
    os.makedirs(f"{RAIZ}/{p['slug']}", exist_ok=True)
    open(f"{RAIZ}/{p['slug']}/index.html", 'w', encoding='utf-8').write(pagina(p, sprite, rodape))
hoje = datetime.date.today().isoformat()
urls = [U] + [U + p['slug'] + '/' for p in P]
open(f'{RAIZ}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{u}</loc><lastmod>{hoje}</lastmod></url>\n' for u in urls) + '</urlset>\n')
print(len(P), 'páginas')
