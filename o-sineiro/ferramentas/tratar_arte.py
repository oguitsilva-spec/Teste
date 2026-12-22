"""Transforma as imagens de arte/originais em sprites prontos (arte/tratadas) e embute tudo no protótipo.

Uso: python ferramentas/tratar_arte.py      (precisa de numpy e pillow)
Os originais nunca são alterados. Para trocar um desenho, substitua o arquivo original e rode de novo.
"""
import base64, io, json, re
from pathlib import Path
import numpy as np
from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
ORI, TRA, JOGO = RAIZ/'arte'/'originais', RAIZ/'arte'/'tratadas', RAIZ/'prototipo'/'index.html'
rng = np.random.default_rng(7)

def abrir(nome):
    return np.asarray(Image.open(ORI/f'{nome}.webp').convert('RGB')).astype(int)

def fundo(im, tipo):
    """Máscara dos pixels de fundo, inclusive a franja misturada com a cor do fundo."""
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    if tipo == 'verde': return g - np.maximum(r, b) > 14
    if tipo == 'magenta': return np.minimum(r, b) - g > 45
    perto = np.abs(im - np.array([192, 192, 194])).max(2) < 14   # cinza: só o que encosta na borda
    m = np.zeros_like(perto); m[0] = perto[0]; m[-1] = perto[-1]; m[:, 0] = perto[:, 0]; m[:, -1] = perto[:, -1]
    while True:
        n = m.copy(); n[1:] |= m[:-1]; n[:-1] |= m[1:]; n[:, 1:] |= m[:, :-1]; n[:, :-1] |= m[:, 1:]; n &= perto
        if (n == m).all(): return m
        m = n

def reduzir(im, bg, passo):
    """Cada célula da grade vira um pixel: a cor mediana, ou transparente se a maioria for fundo."""
    H, W = int(np.ceil(im.shape[0]/passo)), int(np.ceil(im.shape[1]/passo)); out = np.zeros((H, W, 4), np.uint8)
    for y in range(H):
        for x in range(W):
            c = (slice(round(y*passo), max(round(y*passo)+1, round((y+1)*passo))), slice(round(x*passo), max(round(x*passo)+1, round((x+1)*passo))))
            f = ~bg[c]
            if f.size and f.mean() > .5: out[y, x, :3] = np.median(im[c][f], 0); out[y, x, 3] = 255
    return out

def recortar(im, bg, caixa, passo, ancora=None):
    """Recorta uma peça, encosta nas bordas e devolve (sprite, x da âncora)."""
    x0, y0, x1, y1 = caixa; f = ~bg[y0:y1, x0:x1]
    ys, xs = np.where(f.sum(1) > 2)[0], np.where(f.sum(0) > 2)[0]
    a, b, c, d = x0+xs[0], y0+ys[0], x0+xs[-1]+1, y0+ys[-1]+1
    s = reduzir(im[b:d, a:c], bg[b:d, a:c], passo)
    while not s[-1, :, 3].any(): s = s[:-1]
    if ancora == 'cabeca':
        q = np.where(s[:s.shape[0]//5, :, 3] > 0)[1]; ax = (q.min()+q.max())/2
    elif ancora: ax = (ancora-a)/passo
    else: ax = s.shape[1]/2
    return s, round(float(ax), 1)

def dobrar(s):
    """Dobra a resolução arredondando degraus (EPX), para as peças grossas combinarem com o Bento."""
    k = (s.astype(np.int64)*[1, 256, 65536, 1 << 24]).sum(2); p = np.pad(k, 1, mode='edge')
    P, A, B, C, D = k, p[:-2, 1:-1], p[1:-1, 2:], p[1:-1, :-2], p[2:, 1:-1]
    o = np.zeros((k.shape[0]*2, k.shape[1]*2), np.int64)
    o[::2, ::2] = np.where((C == A) & (C != D) & (A != B), A, P); o[::2, 1::2] = np.where((A == B) & (A != C) & (B != D), B, P)
    o[1::2, ::2] = np.where((D == C) & (D != B) & (C != A), C, P); o[1::2, 1::2] = np.where((B == D) & (B != A) & (D != C), D, P)
    return np.stack([(o >> n) & 255 for n in (0, 8, 16, 24)], 2).astype(np.uint8)

def cores(sprites, n):
    """Uma paleta só para o grupo, para a cor não piscar entre quadros."""
    px = np.concatenate([s[s[..., 3] > 0][:, :3] for s in sprites])
    raras = np.unique(px//12, axis=0)*12+6      # cores de pouca área (o dourado do sino) também contam
    px = np.concatenate([px[::max(1, len(px)//20000)]]+[raras]*max(1, 20000//len(raras)))
    pal = Image.fromarray(px[None].astype(np.uint8)).quantize(n, Image.Quantize.MEDIANCUT, kmeans=3)
    for s in sprites:
        m = s[..., 3] > 0; q = Image.fromarray(s[m][:, :3][None]).quantize(palette=pal, dither=0).convert('RGB'); s[m, :3] = np.asarray(q)[0]

pecas = {}
def grupo(arquivo, tipo, passo, itens, n, epx=False, apagar=()):
    im = abrir(arquivo); bg = fundo(im, tipo)
    for x0, y0, x1, y1 in apagar: bg[y0:y1, x0:x1] = True      # sobra de uma pose vizinha
    r = {k: recortar(im, bg, cx, passo, a) for k, (cx, a) in itens.items()}
    cores([s for s, _ in r.values()], n)
    for k, (s, a) in r.items(): pecas[k] = (dobrar(s), a*2) if epx else (s, a)

# ---------- personagens ----------
fila = lambda pre, y=667: {f'{pre}{i}': ((i*500, 0, i*500+500, y), 'cabeca') for i in range(4)}
cort = [0, 390, 740, 1060, 1400, 1774]
grupo('08-bento-direcoes-v2', 'verde', 7.41, {f'p{i}': ((cort[i], 0, cort[i+1], 887), 'cabeca') for i in range(5)}, 28)
grupo('09-andar-direita', 'verde', 7.41, fila('ad'), 28)
grupo('09-andar-frente-v1', 'verde', 7.55, fila('af'), 28)
grupo('09-andar-costas', 'verde', 7.65, fila('ac'), 28)
grupo('09-andar-costas-diagonal', 'verde', 7.65, fila('ax'), 28)
grupo('10-bento-ataque', 'verde', 5.8, {'g1': ((338, 0, 815, 667), 520)}, 40, apagar=[(770, 430, 830, 667)])
grupo('10-bento-ataque', 'verde', 5.8, {'g0': ((0, 0, 338, 667), 190), 'g2': ((770, 0, 1230, 667), 950),
      'rola': ((1240, 0, 1600, 667), 1410), 'dor': ((1620, 0, 2000, 667), 1840)}, 40, apagar=[(760, 200, 830, 430)])
grupo('11-brasa-batalha', 'verde', 3.7, {'b0': ((0, 0, 470, 667), 245), 'b1': ((470, 0, 939, 667), 710), 'b2': ((939, 0, 1508, 667), 1240), 'b3': ((1508, 0, 2000, 667), 1745)}, 40)
s, a = pecas['b3']; t = s.copy(); v = t[..., :3].astype(int)      # apagada, com o sino do peito ainda opaco
m = (v[..., 0]-v[..., 2] > 60) & (np.arange(t.shape[0])[:, None] > t.shape[0]*.38); t[m, :3] = (v[m].mean(1, keepdims=True)*.45+[18, 12, 24]).astype(np.uint8)
ys, xs = np.where(m); pecas['b3x'] = (t, a); nucleo = [round(float(xs.mean()-a), 1), round(float(s.shape[0]-ys.mean()), 1)]
im = abrir('04-anselmo'); bg = fundo(im, 'cinza')
for k, x in (('velho', 0), ('velhox', 822)):                       # a fogueira ao lado dele sai: o jogo usa a da vila
    b = bg.copy(); b[:, :x+272] |= (np.arange(941) > 520)[:, None] & (np.arange(x+272) < x+268)[None]
    b[520:, :x+268] = True; pecas[k] = recortar(im, b, (x+200, 100, x+800, 860), 7.6, x+520)
cores([pecas['velho'][0], pecas['velhox'][0]], 32)

# ---------- objetos ----------
grupo('13b-objetos-vila', 'magenta', 6.4, {'casa': ((40, 60, 460, 440), None), 'pinheiro': ((540, 60, 800, 420), None), 'portao': ((900, 90, 1300, 400), None),
      'muro': ((1350, 160, 1750, 360), None), 'fogo': ((100, 520, 350, 790), None), 'cinza': ((540, 620, 790, 790), None),
      'pedra': ((970, 500, 1240, 800), None), 'pedrax': ((1420, 500, 1690, 800), None)}, 40, True)
grupo('13a-objetos-arena', 'verde', 7.4, {'poca': ((30, 260, 450, 520), None)}, 40, True)
grupo('13a-objetos-arena', 'verde', 7.4, {'pocax': ((470, 260, 890, 520), None), 'pilar': ((950, 50, 1200, 580), None),
      'toco': ((1340, 290, 1600, 580), None), 'bola': ((1730, 290, 1930, 490), None)}, 32, True)
grupo('12-chao-arena', 'verde', 4, {'arena': ((20, 110, 1650, 830), None)}, 24)
s, _ = pecas['portao']; H, W = s.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]; cx, rx = W/2, W*.205      # porta separada do arco
vao = (np.abs(xx+.5-cx) < rx) & (yy > H*.275) & ((yy > H*.275+rx) | ((xx+.5-cx)**2+(yy-H*.275-rx)**2 < rx**2))
p = s.copy(); p[~vao] = 0; s[vao] = 0; ys, xs = np.where(vao); pecas['porta'] = (p[ys.min():, xs.min():xs.max()+1], (xs.max()+1-xs.min())/2)

# ---------- chão da vila: costura trechos limpos da cena de referência ----------
ref = abrir('05-vila-referencia'); z = np.zeros(ref.shape[:2], bool)
img = reduzir(ref, z, 4.49)[..., :3].astype(int); E = 4.49
def tecido(caixas, W, H, n=16, o=6):
    font = [img[int(b/E)+1:int(d/E), int(a/E)+1:int(c/E)] for a, b, c, d in caixas]; out = np.zeros((H+n, W+n, 3), int)
    for y in range(0, H, n-o):
        for x in range(0, W, n-o):
            best = None
            for _ in range(16):
                f = font[rng.integers(len(font))]; i, j = rng.integers(f.shape[0]-n+1), rng.integers(f.shape[1]-n+1); q = f[i:i+n, j:j+n]
                e = ((q-out[y:y+n, x:x+n])**2).sum(2); c = (e[:, :o].sum() if x else 0)+(e[:o].sum() if y else 0)
                if best is None or c < best[0]: best = (c, q, e)
            _, q, e = best; m = np.ones((n, n), bool)
            for eixo, usa in ((0, x), (1, y)):                    # corte de menor diferença na sobreposição
                if not usa: continue
                w = (e if eixo == 0 else e.T)[:, :o].astype(float)
                for r in range(1, n): w[r] += [w[r-1, max(0, k-1):k+2].min() for k in range(o)]
                k = int(w[-1].argmin()); mm = np.ones((n, n), bool)
                for r in range(n-1, -1, -1):
                    mm[r, :k] = False
                    if r: lo = max(0, k-1); k = lo+int(w[r-1, lo:k+2].argmin())
                m &= mm if eixo == 0 else mm.T
            out[y:y+n, x:x+n][m] = q[m]
    return out[:H, :W]
X0, Y0, X1, Y1, D = -11, 15, 37, 54, 17                             # área em unidades do jogo; D = pixels por unidade
W, H = (X1-X0)*D, (Y1-Y0)*D
pedra = tecido([(510, 490, 700, 690), (840, 650, 1000, 780), (812, 290, 900, 500)], W, H)
terra = tecido([(1000, 500, 1150, 600), (1160, 495, 1290, 580), (920, 290, 1035, 400)], W, H)
mato = tecido([(540, 5, 680, 95), (905, 5, 985, 160), (400, 870, 640, 938)], W, H, 13, 5)
gx, gy = np.meshgrid(X0+(np.arange(W)+.5)/D, Y0+(np.arange(H)+.5)/D)
ru = rng.random((H//5+3, W//5+3)); ru = np.asarray(Image.fromarray((ru*255).astype(np.uint8)).resize((W, H), Image.Resampling.BICUBIC))/255-.5
ret = lambda a, b, c, d: np.maximum(np.maximum(a-gx, gx-c), np.maximum(b-gy, gy-d))        # distância até um retângulo
trilha = np.minimum(np.abs(gx-13)-1.35, np.hypot((gx-13)/1.5, gy-34.6)-3.4)
trilha = np.where((gy > 15), np.minimum(trilha, ret(5, 34.9, 21, 36.2)), trilha); trilha = np.where(gy > 40, np.abs(gx-13)-1.3, trilha)
chao = np.where((np.minimum(ret(4, 27, 22, 39.6), np.minimum(ret(11, 15, 15, 27.5), ret(3, 22.4, 12, 25)))+ru*1.6 < 0)[..., None], terra, mato)
chao = np.where((trilha+ru*.9 < 0)[..., None], pedra, chao).astype(float)
for x, y, w, d in [(7, 29, 4.2, 2.4), (19.2, 32.8, 4.2, 2.4), (7, 35.6, 4.2, 2.4)]:          # mato no pé das casas
    chao = np.where((ret(x-w/2-.3, y-d/2, x+w/2+.3, y+d/2+.5)+ru*1.2 < 0)[..., None], mato, chao)
esc = np.clip((gy-16)/6+ru*.5, 0, 1)[..., None]; chao = chao*esc+np.array([33, 27, 40])*(1-esc)       # escurece rumo à arena
beira = np.clip(1.2-np.maximum(np.maximum(3-gx, gx-23), gy-40.5)/12, 0, 1)[..., None]; chao = chao*beira+np.array([33, 27, 40])*(1-beira)
chao = Image.fromarray(chao.clip(0, 255).astype(np.uint8)).quantize(64, dither=0)
# muro visto de topo, para as laterais da vila (a referência é levemente inclinada; aqui fica reta)
v = np.stack([ref[y, round(1521+(y-225)*.049):round(1521+(y-225)*.049)+37] for y in range(392, 562)])
pecas['lado'] = (dobrar(reduzir(v, np.zeros(v.shape[:2], bool), 4.49)), 9.0)

# ---------- pedras soltas em volta da arena ----------
ref = abrir('06-arena-referencia'); bg = np.abs(ref-np.array([33, 27, 40])).max(2) < 9
for k, cx in {'r0': (178, 24, 266, 80), 'r1': (1520, 194, 1610, 252), 'r2': (1500, 760, 1615, 830), 'r3': (100, 78, 208, 134), 'r4': (1482, 98, 1640, 156)}.items():
    s, a = recortar(ref, bg, cx, 5.4); pecas[k] = (dobrar(s), a*2)

# ---------- PROVISÓRIO: ícones, móveis e interior desenhados por código, até a arte dos prompts 14 a 17 chegar ----------
TOM = dict(o='17121c', r='d8434f', w='f3d9d0', d='8f2438', y='f2c14e', g='b57a2a', b='7a4a32', c='a9744a', e='4e2c22', u='4d5f9a', p='b07898', m='7c6a86', k='2a2230', l='c08a5a', v='3f8fd0')
TOM = {k: tuple(int(v[i:i+2], 16) for i in (0, 2, 4)) for k, v in TOM.items()}
def icone(nome, txt, troca={}):
    ls = txt.split(); w = max(map(len, ls)); s = np.zeros((len(ls), w, 4), np.uint8)
    for y, l in enumerate(ls):
        for x, ch in enumerate(l):
            if ch != '.': s[y, x] = (*TOM[troca.get(ch, ch)], 255)
    pecas[nome] = (s, w/2)
CORACAO = '..oo...oo.. .orro.orro. orwrrorrrro orwrrrrrrro orrrrrrrrdo .orrrrrrdo. ..orrrrdo.. ...orrdo... ....oro.... .....o.....'
icone('i_vida', CORACAO); icone('i_vazio', CORACAO, dict(r='k', w='m', d='k'))
icone('i_pocao', '...ooooo... ...obcbo... ....owo.... ....owo.... ...owwwo... ..owrrrwo.. .orwrrrrro. .orwrrrrro. .orrrrrrdo. .orrrrrddo. ..orrrddo.. ...ooooo...')
icone('i_sino', '.....o..... ....oyo.... ...oywyo... ...oywyo... ...oywyo... ..oywyyyo.. ..oywyygo.. .oywyyyygo. oyyyyyyyggo ooooooooooo ....ogo.... .....o.....')
icone('i_poder', 'y.....o.....y .y...oyo...y. ....oywyo.... ....oywyo.... yy..oywyo..yy ...oywyyyo... ...oywyygo... ..oywyyyygo.. .oyyyyyyyggo. .ooooooooooo. y....ogo....y .y....o....y. y.....y.....y')
icone('i_botas', '..ooooo.... ..ollbo.... ..occco.... ..obbbo.... ..obbbo.... ..obbbbo... ..obbbbboo. .obbbbbbbbo .obbbbbbbbo .oeeeeeeeeo .oooooooooo')
icone('i_casaco', '...oo...oo... ..opuo.oupo.. .ouupuoupuuo. ouuuupupuuuuo ouuouupuuouuo ouuouupuuouuo opuoccyccoupo .oo.uupuuo.oo ...ouupuuo... ..ouuupuuuo.. ..oppppppppo. ..ooooooooo..')
icone('i_luvas', '...o.o.o... ..olololo.. ..olololoo. ..olllllolo ..olllllllo ..ollllllo. ..olllllo.. ...olllo... ..obyyybo.. ..obbbbbo.. ..ooooooo..')
icone('i_capuz', '...ooooo... ..ommmmmo.. .omppmmmmo. ommooooommo omokkkkkomo omokkkkkomo omokkkkkomo ommokkkommo .ommoyommo. ..ommommo.. ...ooooo...')
icone('i_bolsa', '...ooooo... ..obo.obo.. ..ooooooo.. .obbbbbbbo. obbcccccbbo obccccccccbo obbbooobbbo obbboyobbbo obbbooobbbo .oeeeeeeeo. ..ooooooo..')
def movel(nome, w, h, partes, epx=True):
    """partes: (x, y, largura, altura, cor[, contorno]) desenhadas em ordem."""
    s = np.zeros((h, w, 4), np.uint8)
    for x, y, a, b, c, *semborda in partes:
        if not semborda: s[y:y+b, x:x+a] = (*TOM['o'], 255); x, y, a, b = x+1, y+1, a-2, b-2
        s[y:y+b, x:x+a] = (*TOM[c], 255)
    pecas[nome] = (s, w/2)
f1 = lambda x, y, a, b, c: (x, y, a, b, c, 1)
movel('bau', 26, 20, [(0, 0, 26, 11, 'c'), f1(1, 7, 24, 2, 'b'), (0, 9, 26, 11, 'b'), f1(1, 16, 24, 3, 'e'), f1(4, 1, 2, 18, 'g'), f1(20, 1, 2, 18, 'g'), (10, 7, 6, 7, 'y'), f1(12, 10, 2, 2, 'o')])
movel('bauab', 26, 24, [(0, 0, 26, 9, 'b'), f1(1, 1, 24, 2, 'c'), (0, 8, 26, 7, 'k'), (0, 13, 26, 11, 'b'), f1(1, 20, 24, 3, 'e'), f1(4, 14, 2, 9, 'g'), f1(20, 14, 2, 9, 'g')])
movel('pote', 13, 15, [(3, 0, 7, 4, 'l'), (1, 3, 11, 12, 'c'), f1(2, 5, 2, 7, 'l'), f1(3, 12, 8, 2, 'b')])
movel('cama', 26, 42, [(0, 0, 26, 10, 'b'), f1(1, 1, 24, 2, 'c'), (1, 6, 24, 34, 'w'), (4, 8, 18, 8, 'w'), (1, 18, 24, 20, 'u'), f1(2, 19, 22, 3, 'p'), f1(4, 26, 2, 9, 'm'), f1(18, 25, 2, 10, 'm'), (0, 36, 26, 6, 'b')])
movel('mesa', 38, 24, [(2, 12, 5, 12, 'e'), (31, 12, 5, 12, 'e'), (0, 3, 38, 14, 'c'), f1(1, 13, 36, 3, 'b'), f1(5, 6, 12, 1, 'l'), f1(20, 9, 13, 1, 'l'), (9, 4, 7, 5, 'w'), (25, 0, 4, 9, 'w'), f1(26, 0, 2, 2, 'y')])
movel('estante', 34, 38, [(0, 0, 34, 38, 'b'), f1(2, 3, 30, 9, 'k'), f1(2, 15, 30, 9, 'k'), f1(2, 27, 30, 8, 'k'), f1(4, 5, 3, 7, 'r'), f1(8, 4, 3, 8, 'u'), f1(12, 6, 4, 6, 'g'), f1(22, 6, 6, 6, 'm'), f1(5, 18, 6, 6, 'l'), f1(15, 17, 3, 7, 'p'), f1(19, 18, 3, 6, 'u'), f1(24, 19, 5, 5, 'v'), f1(6, 29, 8, 6, 'c'), f1(20, 30, 9, 5, 'g')])
movel('bigorna', 28, 20, [(4, 13, 20, 7, 'b'), (10, 7, 8, 8, 'm'), (0, 0, 28, 8, 'm'), f1(2, 1, 24, 2, 'p')])
movel('tapete', 66, 38, [(0, 0, 66, 38, 'd'), f1(3, 3, 60, 32, 'g'), f1(4, 4, 58, 30, 'd'), f1(24, 14, 18, 10, 'g'), f1(26, 15, 14, 8, 'm')])
ref = abrir('05-vila-referencia'); img = reduzir(ref, np.zeros(ref.shape[:2], bool), 4.49)[..., :3].astype(int)
sala = np.zeros((158, 187, 3), int)+np.array([26, 20, 32]); sala[2:39, 5:182] = tecido([(200, 205, 430, 255), (1040, 205, 1165, 250)], 177, 37, 9, 3)
tab = np.array([[104, 70, 58], [96, 63, 54], [112, 77, 62], [90, 58, 52]])
for i in range(12):                                               # assoalho: 11 fileiras de tábuas com emendas alternadas
    y0, y1 = 39+i*10, min(149, 49+i*10)
    if y0 >= 149: break
    for j, x in enumerate(range(5-(i*23) % 44, 182, 44)):
        a, b = max(5, x), min(182, x+44)
        if b <= a: continue
        sala[y0:y1, a:b] = tab[(i*7+j*3) % 4]; sala[y0, a:b] += 12; sala[y1-1, a:b] = [52, 34, 40]; sala[y0:y1, b-1] = [52, 34, 40]
sala[39:43, 5:182] = sala[39:43, 5:182]//2; sala[146:158, 80:107] = [140, 104, 130]; sala[146:158, 80:82] = sala[146:158, 105:107] = [52, 34, 40]
jan = pecas['casa'][0][52:72, 26:44]                              # janela acesa reaproveitada da casa
for x in (30, 139): m = jan[..., 3] > 0; sala[10:10+jan.shape[0], x:x+jan.shape[1]][m] = jan[..., :3][m]
pecas['sala'] = (np.dstack([sala, np.full(sala.shape[:2], 255)]).clip(0, 255).astype(np.uint8), 93.5)

# ---------- folha única ----------
L = 640; x = y = alt = 0; pos = {}
for k, (s, a) in sorted(pecas.items(), key=lambda q: -q[1][0].shape[0]):
    h, w = s.shape[:2]
    if x+w+2 > L: x, y, alt = 0, y+alt+2, 0
    pos[k] = [x, y, w, h, round(a, 1)]; x += w+2; alt = max(alt, h)
folha = np.zeros((y+alt, L, 4), np.uint8)
for k, (a, b, w, h, _) in pos.items(): folha[b:b+h, a:a+w] = pecas[k][0]
TRA.mkdir(exist_ok=True)
Image.fromarray(folha).save(TRA/'folha.png', optimize=True); chao.save(TRA/'chao-vila.png', optimize=True)
Image.open(ORI/'03-escala.webp').convert('RGB').resize((470, 836), Image.Resampling.LANCZOS).save(TRA/'capa.webp', quality=78, method=6)
dados = {'pos': pos, 'nucleo': nucleo, 'chao': [X0, Y0, X1-X0, Y1-Y0]}
(TRA/'folha.json').write_text(json.dumps(dados))
uri = lambda n, t: f'data:image/{t};base64,'+base64.b64encode((TRA/n).read_bytes()).decode()
bloco = 'const ARTE='+json.dumps({**dados, 'folha': uri('folha.png', 'png'), 'vila': uri('chao-vila.png', 'png'), 'capa': uri('capa.webp', 'webp')}, separators=(',', ':'))+';'
html = JOGO.read_text(encoding='utf-8')
novo, n = re.subn(r'(/\*ARTE:inicio\*/).*?(/\*ARTE:fim\*/)', lambda m: m[1]+bloco+m[2], html, flags=re.S)
if n: JOGO.write_text(novo, encoding='utf-8')
print(folha.shape, {f.name: f.stat().st_size//1024 for f in TRA.iterdir()}, 'embutido' if n else 'sem marcador no HTML', nucleo)
