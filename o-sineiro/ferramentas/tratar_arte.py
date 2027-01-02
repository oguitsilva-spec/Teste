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
    if tipo == 'sino': return g-r > 90
    if tipo == 'magenta': return np.minimum(r, b) - g > 45
    if tipo == 'rosa':                                          # magenta, mas preserva flores e panos roxos: a franja só sai se encostar no fundo
        v = np.minimum(r, b) - g; m = v > 130
        for _ in range(5):
            n = m.copy(); n[1:] |= m[:-1]; n[:-1] |= m[1:]; n[:, 1:] |= m[:, :-1]; n[:, :-1] |= m[:, 1:]; m = n & (v > 45)
        return m
    perto = im.max(2) < 14 if tipo == 'preto' else np.abs(im - np.array([192, 192, 194])).max(2) < 14   # cinza: só o que encosta na borda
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
    if tipo == 'sino':                                         # contorno esverdeado vira bronze
        v = im[..., :2].max(2, keepdims=True); im = np.where((im[..., 1] > im[..., 0]*.86)[..., None] & (v < 215), v*np.array([.95, .55, .2]), im).astype(int)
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
X0, Y0, X1, Y1, D = -11, 15, 41, 54, 17                             # área em unidades do jogo; D = pixels por unidade
W, H = (X1-X0)*D, (Y1-Y0)*D
pedra = tecido([(510, 490, 700, 690), (840, 650, 1000, 780), (812, 290, 900, 500)], W, H)
terra = tecido([(1000, 500, 1150, 600), (1160, 495, 1290, 580), (920, 290, 1035, 400)], W, H)
mato = tecido([(540, 5, 680, 95), (905, 5, 985, 160), (400, 870, 640, 938)], W, H, 13, 5)
gx, gy = np.meshgrid(X0+(np.arange(W)+.5)/D, Y0+(np.arange(H)+.5)/D)
ru = rng.random((H//5+3, W//5+3)); ru = np.asarray(Image.fromarray((ru*255).astype(np.uint8)).resize((W, H), Image.Resampling.BICUBIC))/255-.5
ret = lambda a, b, c, d: np.maximum(np.maximum(a-gx, gx-c), np.maximum(b-gy, gy-d))        # distância até um retângulo
trilha = np.minimum(np.abs(gx-13)-1.35, np.hypot((gx-13)/1.5, gy-34.6)-3.4)
trilha = np.where((gy > 15), np.minimum(trilha, ret(5, 34.9, 21, 36.2)), trilha); trilha = np.where(gy > 40, np.abs(gx-13)-1.3, trilha)
chao = np.where((np.minimum(ret(4, 27, 26, 39.6), np.minimum(ret(11, 15, 15, 27.5), ret(3, 22.4, 12, 25)))+ru*1.6 < 0)[..., None], terra, mato)
chao = np.where((trilha+ru*.9 < 0)[..., None], pedra, chao).astype(float)
for x, y, w, d in [(7, 29, 4.2, 2.4), (22.6, 33.6, 4.2, 2.4), (7, 35.6, 4.2, 2.4)]:          # mato no pé das casas
    chao = np.where((ret(x-w/2-.3, y-d/2, x+w/2+.3, y+d/2+.5)+ru*1.2 < 0)[..., None], mato, chao)
esc = np.clip((gy-16)/6+ru*.5, 0, 1)[..., None]; chao = chao*esc+np.array([33, 27, 40])*(1-esc)       # escurece rumo à arena
beira = np.clip(1.2-np.maximum(np.maximum(3-gx, gx-27), gy-40.5)/12, 0, 1)[..., None]; chao = chao*beira+np.array([33, 27, 40])*(1-beira)
chao = Image.fromarray(chao.clip(0, 255).astype(np.uint8)).quantize(64, dither=0)
# muro visto de topo, para as laterais da vila (a referência é levemente inclinada; aqui fica reta)
v = np.stack([ref[y, round(1521+(y-225)*.049):round(1521+(y-225)*.049)+37] for y in range(392, 562)])
pecas['lado'] = (dobrar(reduzir(v, np.zeros(v.shape[:2], bool), 4.49)), 9.0)

# ---------- pedras soltas em volta da arena ----------
ref = abrir('06-arena-referencia'); bg = np.abs(ref-np.array([33, 27, 40])).max(2) < 9
for k, cx in {'r0': (178, 24, 266, 80), 'r1': (1520, 194, 1610, 252), 'r2': (1500, 760, 1615, 830), 'r3': (100, 78, 208, 134), 'r4': (1482, 98, 1640, 156)}.items():
    s, a = recortar(ref, bg, cx, 5.4); pecas[k] = (dobrar(s), a*2)

# ---------- interface, itens, interiores e poder ----------
lin = lambda nomes, xs, y0, y1: {k: ((a, y0, b, y1), None) for k, a, b in zip(nomes, xs, xs[1:])}
grupo('14-icones', 'verde', 8, {**lin(['i_martelo', 'i_bota', 'i_sino', 'i_poder'], [30, 435, 910, 1280, 1774], 0, 450),
      **lin(['i_pocao', 'i_bolsa'], [40, 430, 890], 455, 887)}, 40)
grupo('14-icones', 'verde', 21, lin(['i_vida', 'i_vazio'], [890, 1325, 1774], 455, 887), 12)
grupo('16-itens', 'verde', 8, {**lin(['i_luvas', 'i_casaco', 'i_botas'], [0, 510, 1020, 1536], 0, 520), **lin(['i_capuz', 'i_fita', 'i_guizo'], [0, 520, 1040, 1536], 530, 1024)}, 48)
for k, cor in (('i_badalo', (1.12, .84, .3)), ('i_dente', (1.15, .42, .3)), ('i_gota', (.42, .78, 1.2)), ('i_trevo', (.5, 1.05, .5))):      # o amuleto de prata em outras cores
    s, a = pecas['i_guizo']; s = s.copy(); v = s[..., :3].astype(int); m = (v.max(2)-v.min(2) < 26) & (v.max(2) > 60)
    s[m, :3] = (v[m].mean(1, keepdims=True)*np.array(cor)).clip(0, 255).astype(np.uint8); pecas[k] = (s, a)
grupo('18-moveis', 'magenta', 7.5, {**lin(['bau', 'bauab', 'pote', 'cacos', 'cama'], [40, 410, 820, 1170, 1560, 1983], 0, 400),
      **lin(['mesa', 'estante', 'bigorna', 'costura', 'tapete'], [30, 430, 790, 1160, 1550, 1983], 420, 793)}, 48)
grupo('17-interior', 'preto', 5.8, {'sala': ((40, 110, 1214, 1144), None)}, 40)
grupo('19-grande-badalada', 'sino', 7.4, lin(['sino0', 'sino1', 'sino2', 'sino3'], [0, 487, 1000, 1505, 2000], 0, 667), 20)
grupo('21-brasa-costas', 'verde', 3.7, {'c0': ((0, 0, 460, 667), 240), 'c1': ((460, 0, 925, 667), 700), 'c2': ((925, 0, 1508, 667), 1240), 'c3': ((1508, 0, 2000, 667), 1745)}, 40)

# ---------- Bento com a armadura completa ----------
# Só existe arte parado (prompt 20). Nos quadros andando, os ombros vêm da pose parada e as mãos ganham a cor da luva;
# nos golpes, só a luva. Quando houver arte própria (prompts 22 e 23), troque este trecho por grupo(...).
grupo('20-bento-armadura', 'verde', 7.41, {f'Ap{i}': ((cort[i], 0, cort[i+1], 887), 'cabeca') for i in range(5)}, 40)
def luva(s):
    r, g, b = (s[..., n].astype(int) for n in range(3)); m = (s[..., 3] > 0) & (r > 165) & (g > 85) & (g < 185) & (r-g > 45) & (b > 55) & (b < 140)
    m &= np.arange(s.shape[0])[:, None] > s.shape[0]*.44
    luz = (s[..., :3].astype(int).sum(2)/3 > 150)[..., None]; s[..., :3] = np.where(m[..., None], np.where(luz, [122, 74, 50], [92, 54, 42]), s[..., :3])
for pre, base in (('ad', 'Ap2'), ('af', 'Ap0'), ('ac', 'Ap4'), ('ax', 'Ap3')):
    q, qa = pecas[base]
    for i in range(4):
        s, a = pecas[f'{pre}{i}']; s = s.copy(); luva(s); dx = round(a-qa)
        for y in range(20, 33):
            for x in range(q.shape[1]):
                X = x+dx
                if 0 <= X < s.shape[1] and q[y, x, 3] and abs(x-qa) < 11 and y+1 < s.shape[0]: s[y+1, X] = q[y, x]
        pecas[f'A{pre}{i}'] = (s, a)
for k in ('g0', 'g1', 'g2', 'rola', 'dor'): s = pecas[k][0].copy(); luva(s); pecas['A'+k] = (s, pecas[k][1])

# ---------- moradores, Clara, fagulhas, chama guardiã e objetos da mata ----------
grupo('28-moradores', 'rosa', 6.5, {'n_tome': ((40, 60, 400, 640), 'cabeca'), 'n_rosa': ((460, 60, 730, 640), 'cabeca'), 'n_nico': ((820, 180, 1050, 640), 'cabeca'), 'n_jacinta': ((1120, 90, 1470, 640), 'cabeca')}, 56)
grupo('28-moradores', 'rosa', 6.5, {'banca': ((1520, 100, 1980, 640), None)}, 40)
grupo('25-clara', 'verde', 7.41, {f'cl{i}': (((100, 430, 760, 1040, 1450, 1774)[i], 200, (330, 660, 1000, 1370, 1774)[i], 780), None) for i in range(5)}, 28)
grupo('26-fagulhas-guardia', 'verde', 8.4, {**{f'fg{i}': ((a, 400, b, 640), None) for i, (a, b) in enumerate([(20, 200), (230, 400), (440, 610), (660, 850)])},
      'gu0': ((860, 120, 1262, 640), None), 'gu1': ((1264, 120, 1650, 640), None), 'gux': ((1655, 120, 1990, 640), None)}, 24, True)
grupo('27-objetos-mata', 'rosa', 6.4, {'caverna': ((0, 60, 430, 410), None), 'estela': ((440, 60, 690, 410), None), 'seca': ((705, 50, 1085, 410), None), 'tronco': ((1090, 180, 1410, 400), None),
      'arbusto': ((1440, 180, 1730, 390), None), 'placa': ((80, 540, 310, 810), None), 'estatua': ((715, 460, 1020, 830), None), 'ossos': ((1060, 610, 1370, 810), None), 'grade': ((1395, 540, 1750, 810), None)}, 48, True)
yy, xx = np.mgrid[0:14, 0:12]; d = np.hypot((xx-5.5)/5.6, (yy-6.5)/6.6); m = np.zeros((14, 12, 4), np.uint8)          # moeda
m[d < 1] = [74, 44, 24, 255]; m[d < .82] = [242, 193, 78, 255]; m[(d < .82) & (xx+yy > 14)] = [201, 138, 44, 255]; m[4:10, 5:7] = [150, 96, 34, 255]; m[3:5, 3:5] = [255, 241, 196, 255]
pecas['moeda'] = (m, 6.0)

# ---------- mapas da mata e da masmorra: o jogo usa estes mesmos números para saber onde dá para andar ----------
# mata: caminhos [x1, y1, x2, y2, meia largura]; clareira = começo e fim no mesmo ponto. gruta: salas [x1, y1, x2, y2]
MATA = [[22, 47.5, 22, 36, 2.6], [22, 36, 22, 36, 5], [22, 36, 11, 32, 2.5], [10, 32, 10, 32, 4.6], [22, 36, 32, 30, 2.5], [32, 30, 32, 30, 4.8],
        [32, 30, 31, 22, 2.5], [31, 22, 22, 20, 2.5], [22, 19.5, 22, 19.5, 6.2], [10, 32, 8, 25, 2.4], [8, 25, 12, 20, 2.4], [12, 20, 22, 20, 2.5],
        [12, 20, 9, 14, 2.4], [9, 13.5, 9, 13.5, 4.4], [22, 19.5, 24, 12, 2.3], [24, 12, 24, 8, 2.5], [24, 7.5, 24, 7.5, 4.8]]
GRUTA = [[10.4, 43, 15.6, 49.5], [5, 36, 21, 45], [1, 38, 6, 42.2], [-5, 36.5, 3, 44], [10.2, 31, 15.8, 37], [4, 22.5, 22, 33],
         [21, 25, 25, 29.6], [23.5, 23.5, 32, 32], [11.2, 17.5, 14.8, 23.5]]
def malha(x0, y0, x1, y1):
    W, H = (x1-x0)*D, (y1-y0)*D; r = rng.random((H//5+3, W//5+3))
    r = np.asarray(Image.fromarray((r*255).astype(np.uint8)).resize((W, H), Image.Resampling.BICUBIC))/255-.5
    return W, H, *np.meshgrid(x0+(np.arange(W)+.5)/D, y0+(np.arange(H)+.5)/D), r
lado_a_lado = lambda p, W, H: np.tile(p, (H//p.shape[0]+1, W//p.shape[1]+1, 1))[:H, :W].astype(float)
CM, CG = [-5, -4, 47, 54], [-9, 10, 35, 54]; escuro = np.array([33, 27, 40])
W, H, mx, my, mr = malha(*CM); d = np.full((H, W), 99.)
for a, b, c, e, r in MATA:
    vx, vy = c-a, e-b; k = np.clip(((mx-a)*vx+(my-b)*vy)/max(vx*vx+vy*vy, 1e-6), 0, 1); d = np.minimum(d, np.hypot(mx-a-k*vx, my-b-k*vy)-r)
relva = lado_a_lado(mato, W, H)*[.62, .86, .84]; barro = lado_a_lado(terra, W, H)*[.86, .86, .84]
cm = np.where((d+.35+mr*1.3 < 0)[..., None], barro, relva)*np.clip(1.1-np.maximum(d, 0)/7, .25, 1)[..., None]
chao_mata = Image.fromarray(cm.clip(0, 255).astype(np.uint8)).quantize(40, dither=0)
W, H, mx, my, mr = malha(*CG); d = np.full((H, W), 99.)
for a, b, c, e in GRUTA: d = np.minimum(d, np.maximum(np.maximum(a-mx, mx-c), np.maximum(b-my, my-e)))
piso = lado_a_lado(pedra, W, H)*[.56, .53, .62]; dentro = d < 0; tij = pecas['sala'][0][14:44, 68:132, :3]; h = 30
cg = np.where(dentro[..., None], piso*np.clip(.74-d*.35, .74, 1)[..., None], escuro)
perto = np.zeros_like(dentro)
for k in range(-5, 6): perto |= np.roll(dentro, k, 0) | np.roll(dentro, k, 1)
cg = np.where((perto & ~dentro)[..., None], np.array([92, 72, 92]), cg)                                   # beirada de pedra
for y in range(H-1):                                                                                     # parede de frente, acima de cada sala
    for x in np.where(dentro[y+1] & ~dentro[y])[0]:
        for k in range(h+4):
            if y-k < 0 or dentro[y-k, x]: break
            cg[y-k, x] = tij[h-1-k, x % 64]*.8 if k < h else np.array([124, 98, 116])
cg *= np.clip((my-17.5)/2, 0, 1)[..., None]*1; cg += escuro*(1-np.clip((my-17.5)/2, 0, 1))[..., None]
chao_gruta = Image.fromarray(cg.clip(0, 255).astype(np.uint8)).quantize(40, dither=0)

# ---------- capela, medalha, terço e altar: provisórios, desenhados aqui até chegar a arte dos prompts 29 e 30 ----------
ESC = [23, 14, 33]
def tela(h, w): return np.zeros((h, w, 4), np.uint8)
def pinte(s, y0, x0, y1, x1, c): s[y0:y1, x0:x1] = [*c, 255]
def contorno(s):
    m = s[..., 3] > 0; v = np.zeros_like(m); v[1:] |= m[:-1]; v[:-1] |= m[1:]; v[:, 1:] |= m[:, :-1]; v[:, :-1] |= m[:, 1:]; s[v & ~m] = [*ESC, 255]
def cruz(s, y, x, h, c, e=2):                                    # (y, x) é o topo; e = grossura
    pinte(s, y, x, y+h, x+e, c); pinte(s, y+h//4, x-h//4, y+h//4+e, x+e+h//4, c)
casa = pecas['casa'][0]; TOPO = 42; s = tela(casa.shape[0]+TOPO, casa.shape[1]); q = casa.copy()
q[10:28, 19:41] = casa[10:28, 60:82]; q[:10] = 0                   # sai a chaminé
v = q[..., :3].astype(int); telha = (v[..., 2] > v[..., 0]+14) & (np.arange(q.shape[0])[:, None] < 50) & (q[..., 3] > 0)
q[telha, :3] = np.stack([v[..., 2]*.98, v[..., 0]*.82, v[..., 0]*.72], 2)[telha].clip(0, 255).astype(np.uint8)
v = q[..., :3].astype(int); luz = (v[..., 0] > 200) & (v[..., 2] < 110); luz[:, :28] = False; yy, xx = np.mgrid[0:q.shape[0], 0:q.shape[1]]
for c, m in (([92, 140, 206], (xx < 37) == (yy < 63)), ([206, 78, 86], (xx < 37) != (yy < 63))): q[luz & m, :3] = c      # vitral
s[TOPO:] = q
par = casa[56:88, 10:26]; fr = tela(TOPO+50, 34); fr[:] = np.tile(par, (3, 3, 1))[:fr.shape[0], :34]                      # frente alta, de pedra
yy, xx = np.mgrid[0:fr.shape[0], 0:34]; d = np.abs(xx-16.5); fr[yy < 14+(d-3)*1.05] = 0
vao = (d < 7.5) & (yy > 32) & (yy < 56) & ((yy > 40) | (np.hypot(d, yy-40) < 7.5)); borda = (d < 10) & (yy > 29) & (yy < 59) & ((yy > 40) | (np.hypot(d, yy-40) < 10.2))
fr[borda] = [176, 141, 155, 255]; fr[vao] = [31, 24, 48, 255]                                                            # o lugar do sino, vazio
pinte(fr, 34, 15, 38, 19, [92, 54, 42]); contorno(fr); fr[14:, 0] = fr[14:, 33] = [*ESC, 255]; fr[:28, 0] = fr[:28, 33] = 0
m = fr[..., 3] > 0; s[:TOPO+50, 55:89][m] = fr[m]; c = tela(20, 16); cruz(c, 2, 7, 15, [242, 209, 120]); contorno(c); m = c[..., 3] > 0; s[:20, 64:80][m] = c[m]
pecas['capela'] = (s, pecas['casa'][1])
yy, xx = np.mgrid[0:46, 0:42]; s = tela(46, 42); d = np.hypot(xx-20.5, yy-26.5)                                            # medalha
s[d < 18] = [*ESC, 255]; s[d < 16.5] = [201, 138, 44, 255]; s[d < 14] = [242, 193, 78, 255]; s[d < 12.6] = [214, 158, 60, 255]
s[(d < 16.5) & (d > 14) & (xx+yy < 40)] = [255, 232, 160, 255]; pinte(s, 17, 19, 37, 23, [122, 74, 30]); pinte(s, 25, 11, 29, 31, [122, 74, 30])
for y, x in ((20, 13), (20, 27), (32, 13), (32, 27)): pinte(s, y, x, y+2, x+2, [122, 74, 30])
o = np.hypot(xx-20.5, yy-6); s[(o < 6) & (yy < 10)] = [*ESC, 255]; s[(o < 4.6) & (yy < 10)] = [201, 138, 44, 255]; s[o < 2.2] = 0; pecas['i_medalha'] = (s, 21.0)
s = tela(48, 42)                                                                                                         # terço
for i in range(17):
    a = i/17*2*np.pi+np.pi/2; y, x = 15+np.sin(a)*12, 20.5+np.cos(a)*16; b = np.hypot(np.mgrid[0:48, 0:42][1]-x, np.mgrid[0:48, 0:42][0]-y); r = 3.1 if i else 3.8
    s[b < r+1] = np.where(s[b < r+1][:, 3:] > 0, s[b < r+1], [*ESC, 255]); s[b < r] = [196, 62, 74, 255] if i else [242, 193, 78, 255]; s[b < 1.2] = [240, 150, 150, 255]
c = tela(20, 16); cruz(c, 2, 7, 16, [242, 209, 120], 3); contorno(c); m = c[..., 3] > 0; s[28:48, 13:29][m] = c[m]; pecas['i_terco'] = (s, 21.0)
for k, acesa in (('altar', True), ('altarx', False)):                                                                    # altar, com e sem as velas
    s = tela(66, 72); pinte(s, 34, 6, 64, 66, [124, 98, 116]); pinte(s, 38, 10, 62, 62, [98, 74, 96]); pinte(s, 30, 2, 36, 70, [168, 134, 150])
    pinte(s, 29, 6, 34, 66, [236, 226, 214]); pinte(s, 34, 26, 54, 46, [236, 226, 214]); pinte(s, 51, 26, 53, 46, [214, 158, 60]); cruz(s, 38, 35, 11, [176, 62, 70])
    cruz(s, 3, 34, 27, [122, 74, 42] if acesa else [84, 66, 64], 4)
    for x in (12, 56):
        pinte(s, 26, x-2, 29, x+6, [201, 138, 44]); pinte(s, 14 if acesa else 19, x, 26, x+4, [240, 228, 200])
        if acesa: pinte(s, 7, x+1, 13, x+3, [255, 160, 60]); pinte(s, 9, x, 13, x+4, [255, 208, 96])
    contorno(s); pecas[k] = (s, 36.0)
s = tela(26, 60); pinte(s, 4, 2, 10, 58, [122, 70, 58]); pinte(s, 4, 2, 6, 58, [156, 94, 72]); pinte(s, 13, 2, 18, 58, [140, 82, 64])                 # banco
for x in (4, 51): pinte(s, 2, x, 25, x+5, [92, 54, 52])
contorno(s); pecas['banco'] = (s, 30.0)

# ---------- Fubá, o cão: provisório, até chegar a arte do prompt 31 ----------
def elip(s, cy, cx, ry, rx, c, sob=None):                        # elipse; sob = só pinta em cima do que já existe
    yy, xx = np.mgrid[0:s.shape[0], 0:s.shape[1]]; m = ((yy-cy)/ry)**2+((xx-cx)/rx)**2 <= 1
    if sob is not None: m &= s[..., 3] > 0
    s[m] = [*c, 255]
CAR, CLA, ESU, BRA = [204, 134, 70], [232, 172, 104], [158, 94, 52], [240, 214, 170]
def perna(s, y0, x, y1, x1, c):                                   # do ombro (y0, x) até o pé (y1, x1)
    for y in range(y0, y1+1):
        k = (y-y0)/max(1, y1-y0); a = round(x+(x1-x)*k); pinte(s, y, a, y+1, a+5, c)
    pinte(s, y1-1, x1, y1+1, x1+6, BRA)
def cabeca(s, y, x, dorme=False):                                 # (y, x) é o centro da cabeça, olhando para a direita
    elip(s, y, x, 8.5, 9, CAR); elip(s, y-3.5, x+.5, 4, 6.5, CLA); elip(s, y+3, x+8, 4.3, 6.5, BRA); elip(s, y-.5, x+6, 3, 5, CAR)
    pinte(s, y, x+12, y+3, x+16, ESC); pinte(s, y+5, x+6, y+6, x+12, ESU)
    if dorme: pinte(s, y-1, x+3, y, x+7, ESC)
    else: pinte(s, y-3, x+3, y+1, x+6, ESC); pinte(s, y-3, x+3, y-2, x+4, [255, 255, 255])
    elip(s, y+1, x-6, 8, 4, ESU); elip(s, y-2, x-6.5, 4, 2.4, [180, 112, 60])
def coleira(s, y, x):
    for i in range(9): pinte(s, y+i, x+(i+1)//3, y+i+1, x+(i+1)//3+4, [196, 52, 62])
    elip(s, y+10.5, x+5, 2.9, 2.9, [242, 193, 78]); pinte(s, y+10, x+5, y+12, x+6, [122, 74, 30])
for k, (a, b, c, d, r) in {'cao0': (0, 0, 0, 0, 0), 'cao1': (7, -6, -7, 6, 1), 'cao2': (-6, 5, 6, -5, -1)}.items():      # em pé e dois passos
    s = tela(48, 66); q = 1 if r > 0 else 0
    for i in range(13): elip(s, 21-i*1.05-q, 11-i*.55-(i*r*.12), 2.6, 2.6, ESU if i < 4 else CAR if i < 10 else BRA)     # rabo
    perna(s, 30, 15, 45, 15+c, ESU); perna(s, 30, 36, 45, 36+d, ESU)
    elip(s, 26-q, 27, 8.5, 18, CAR); elip(s, 22-q, 26, 4, 15, CLA); elip(s, 32-q, 29, 3, 11, BRA); elip(s, 23-q, 41, 9, 7, CAR)
    perna(s, 28, 11, 46, 11+a, CAR); perna(s, 28, 40, 46, 40+b, CAR); cabeca(s, 14-q, 47); coleira(s, 18-q, 38); contorno(s); pecas[k] = (s, 30.0)
s = tela(48, 54)                                                  # sentado
for i in range(12): elip(s, 43-i*.5, 13-i*.9, 2.5, 2.5, CAR if i < 8 else BRA)
elip(s, 36, 19, 10, 10, CAR); elip(s, 27, 25, 13, 8, CAR); elip(s, 24, 21, 9, 4, CLA); elip(s, 30, 30, 9, 4, BRA)
perna(s, 28, 25, 45, 25, ESU); perna(s, 28, 29, 46, 30, CAR); elip(s, 38, 17, 7, 7.5, CLA); elip(s, 39, 18, 6.5, 7, CAR); pinte(s, 44, 14, 47, 26, BRA)
cabeca(s, 13, 33); coleira(s, 19, 25); contorno(s); pecas['caos'] = (s, 23.0)
s = tela(32, 60)                                                  # dormindo, enrolado
elip(s, 19, 25, 11, 22, CAR); elip(s, 13, 23, 5.5, 16, CLA); elip(s, 25, 12, 5, 9, ESU); cabeca(s, 21, 41, True)
for i in range(20): elip(s, 27.5, 9+i*1.25, 2.3, 2.3, CAR if i < 15 else BRA)
coleira(s, 17, 31); contorno(s); pecas['caod'] = (s, 28.0)

# ---------- folha única ----------
L = 800; x = y = alt = 0; pos = {}
for k, (s, a) in sorted(pecas.items(), key=lambda q: -q[1][0].shape[0]):
    h, w = s.shape[:2]
    if x+w+2 > L: x, y, alt = 0, y+alt+2, 0
    pos[k] = [x, y, w, h, round(a, 1)]; x += w+2; alt = max(alt, h)
folha = np.zeros((y+alt, L, 4), np.uint8)
for k, (a, b, w, h, _) in pos.items(): folha[b:b+h, a:a+w] = pecas[k][0]
TRA.mkdir(exist_ok=True)
Image.fromarray(folha).save(TRA/'folha.png', optimize=True); chao.save(TRA/'chao-vila.png', optimize=True)
chao_mata.save(TRA/'chao-mata.png', optimize=True); chao_gruta.save(TRA/'chao-gruta.png', optimize=True)
Image.open(ORI/'03-escala.webp').convert('RGB').resize((470, 836), Image.Resampling.LANCZOS).save(TRA/'capa.webp', quality=78, method=6)
for i, c in enumerate('abcdef'):                                                                         # cenas da abertura
    arq = next(ORI.glob(f'24{c}-*.webp')); Image.open(arq).convert('RGB').resize((836, 470), Image.Resampling.LANCZOS).save(TRA/f'cena-{i}.webp', quality=80, method=6)
dados = {'pos': pos, 'nucleo': nucleo, 'chao': [X0, Y0, X1-X0, Y1-Y0],
         'mapas': {'mata': MATA, 'gruta': GRUTA}, 'cmata': [CM[0], CM[1], CM[2]-CM[0], CM[3]-CM[1]], 'cgruta': [CG[0], CG[1], CG[2]-CG[0], CG[3]-CG[1]]}
(TRA/'folha.json').write_text(json.dumps(dados))
uri = lambda n, t: f'data:image/{t};base64,'+base64.b64encode((TRA/n).read_bytes()).decode()
bloco = 'const ARTE='+json.dumps({**dados, 'folha': uri('folha.png', 'png'), 'vila': uri('chao-vila.png', 'png'), 'mata': uri('chao-mata.png', 'png'), 'gruta': uri('chao-gruta.png', 'png'), 'capa': uri('capa.webp', 'webp'), 'cenas': [uri(f'cena-{i}.webp', 'webp') for i in range(6)]}, separators=(',', ':'))+';'
html = JOGO.read_text(encoding='utf-8')
novo, n = re.subn(r'(/\*ARTE:inicio\*/).*?(/\*ARTE:fim\*/)', lambda m: m[1]+bloco+m[2], html, flags=re.S)
if n: JOGO.write_text(novo, encoding='utf-8')
print(folha.shape, {f.name: f.stat().st_size//1024 for f in TRA.iterdir()}, 'embutido' if n else 'sem marcador no HTML', nucleo)
