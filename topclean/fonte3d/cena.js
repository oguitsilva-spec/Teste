// Cena 3D de "Como funciona": poltrona, tapete e carro passando pelas quatro etapas.
// O site usa o arquivo pronto assets/cena3d.js. Para gerar de novo depois de mexer aqui:
//   npm i three esbuild && npx esbuild fonte3d/cena.js --bundle --minify --format=iife --outfile=assets/cena3d.js
import * as T from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const V = (x, y, z) => new T.Vector3(x, y, z);
const lim = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const passo = (a, b, v) => { v = lim((v - a) / (b - a)); return v * v * (3 - 2 * v); };
let semente = 7;
const sorte = () => (semente = (semente * 16807) % 2147483647) / 2147483647;

/* ---------- Texturas ---------- */
function tela(w, h, f) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'));
  const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = 8; return t;
}
const trama = tela(64, 64, g => {
  for (let y = 0; y < 16; y++) for (let x = 0; x < 16; x++) {
    const v = ((x + y) % 2 ? 150 : 90) + sorte() * 50 | 0;
    g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(x * 4, y * 4, 4, 4);
  }
});

/* ---------- Tecido que suja e limpa ----------
   aRef é a posição de repouso no espaço da peça: a sujeira fica colada no tecido mesmo se ele se dobra. */
function tecido(cor, uni, extra = {}) {
  const m = new T.MeshPhysicalMaterial({ color: cor, roughness: .92, sheen: .35, sheenRoughness: .5, sheenColor: new T.Color('#ffffff'), bumpMap: trama, bumpScale: .6, ...extra });
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, uni);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec3 aRef; varying vec3 vRef;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvRef = aRef;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
      varying vec3 vRef; uniform vec3 uEixo; uniform float uFrente, uSujo, uMancha, uMolhado; uniform vec4 uNodoas[4];
      float hs(vec3 p){ p = fract(p*.3183099+.1); p *= 17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
      float ns(vec3 x){ vec3 i=floor(x), f=fract(x); f=f*f*(3.-2.*f);
        return mix(mix(mix(hs(i),hs(i+vec3(1,0,0)),f.x),mix(hs(i+vec3(0,1,0)),hs(i+vec3(1,1,0)),f.x),f.y),
                   mix(mix(hs(i+vec3(0,0,1)),hs(i+vec3(1,0,1)),f.x),mix(hs(i+vec3(0,1,1)),hs(i+vec3(1,1,1)),f.x),f.y),f.z); }
      float fb(vec3 p){ return ns(p)*.5+ns(p*2.1+3.)*.28+ns(p*4.7+9.)*.15+ns(p*11.)*.07; }`)
      .replace('#include <color_fragment>', `#include <color_fragment>
      { float n = fb(vRef*4.2), n2 = fb(vRef*9.+5.);
        float falta = smoothstep(-.015,.03, dot(vRef,uEixo)-uFrente+(n2-.5)*.05);
        float enc = smoothstep(.34,.66,n)*.5+.32;
        diffuseColor.rgb = mix(diffuseColor.rgb, mix(vec3(.21,.15,.09), vec3(.32,.25,.16), n2), enc*uSujo*falta);
        float nd = 0.;
        for(int i=0;i<4;i++){ float d = distance(vRef,uNodoas[i].xyz)/uNodoas[i].w + (n2-.5)*.7; nd = max(nd, smoothstep(1.,.72,d)*(.62+.38*smoothstep(.45,.85,d))); }
        diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.075,.038,.018), nd*uMancha*falta*.86);
        diffuseColor.rgb *= 1.-.16*uMolhado*falta; }`);
  };
  return m;
}
const liso = (cor, r = .5, extra) => new T.MeshPhysicalMaterial({ color: cor, roughness: r, ...extra });

/* ---------- Formas ---------- */
// Almofada: caixa de cantos redondos, estufada para cima (y) e para a frente (z)
function fofo(w, h, d, r, ey = 0, ez = 0, n = 18, bruta) {
  const g = new T.BoxGeometry(w, h, d, n, n, n), p = g.attributes.position, v = V(), q = V();
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i);
    // junta mais pontos nos cantos
    ['x', 'y', 'z'].forEach((k, j) => { const m = [w, h, d][j] / 2, u = v[k] / m; v[k] = m * Math.sin(u * Math.PI / 2) * .55 + v[k] * .45; });
    q.set(lim(v.x, -w / 2 + r, w / 2 - r), lim(v.y, -h / 2 + r, h / 2 - r), lim(v.z, -d / 2 + r, d / 2 - r));
    v.sub(q); if (v.lengthSq() > 1e-9) v.setLength(Math.min(r, Math.max(v.length(), r * (v.length() >= r * .999 ? 1 : 0)) || v.length()));
    v.add(q);
    const ax = 1 - (2 * v.x / w) ** 2;
    v.y += ey * ax * (1 - (2 * v.z / d) ** 2) * Math.sign(v.y);
    v.z += ez * ax * (1 - (2 * v.y / h) ** 2) * Math.sign(v.z);
    p.setXYZ(i, v.x, v.y, v.z);
  }
  if (bruta) return g;
  g.userData.bruta = () => fofo(w, h, d, r, ey, ez, 7, true); // versão leve, só para achar onde o bico encosta
  return alisa(g);
}
// Normais contínuas sem perder os UVs das faces
function alisa(g) {
  g.computeVertexNormals();
  const p = g.attributes.position, n = g.attributes.normal, m = new Map(), c = a => Math.round(a * 2e3) + 4096, k = i => (c(p.getX(i)) * 8192 + c(p.getY(i))) * 8192 + c(p.getZ(i));
  for (let i = 0; i < p.count; i++) { const s = m.get(k(i)) || V(); s.x += n.getX(i); s.y += n.getY(i); s.z += n.getZ(i); m.set(k(i), s); }
  for (let i = 0; i < p.count; i++) { const s = m.get(k(i)), l = s.length() || 1; n.setXYZ(i, s.x / l, s.y / l, s.z / l); }
  return g;
}
const uvs = (g, x, y) => { const u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, u.getX(i) * x, u.getY(i) * y); return g; };
function cordao(w, d, r, y, mat, raio = .012) { // vivo costurado em volta da almofada
  const s = new T.Shape(), a = w / 2, b = d / 2;
  s.moveTo(-a + r, -b); s.lineTo(a - r, -b); s.quadraticCurveTo(a, -b, a, -b + r); s.lineTo(a, b - r); s.quadraticCurveTo(a, b, a - r, b); s.lineTo(-a + r, b); s.quadraticCurveTo(-a, b, -a, b - r); s.lineTo(-a, -b + r); s.quadraticCurveTo(-a, -b, -a + r, -b);
  const c = new T.CatmullRomCurve3(s.getSpacedPoints(90).slice(0, -1).map(p => V(p.x, y, p.y)), true);
  return new T.Mesh(new T.TubeGeometry(c, 160, raio, 8, true), mat);
}
const malha = (g, m, x = 0, y = 0, z = 0) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); return o; };

function uniformes(eixo, nodoas) {
  return { uEixo: { value: eixo }, uFrente: { value: -9 }, uSujo: { value: 1 }, uMancha: { value: 1 }, uMolhado: { value: 0 }, uNodoas: { value: nodoas.map(n => new T.Vector4(...n)) } };
}

/* ---------- Poltrona ---------- */
function poltrona() {
  const g = new T.Group(), uni = uniformes(V(1, 0, 0), [[.12, .5, .22, .15], [-.2, .92, -.12, .13], [.47, .67, .2, .12], [-.16, .5, .36, .1]]);
  const pano = tecido('#0e7476', uni), vivo = tecido('#084b4d', uni, { bumpMap: null }), pe = liso('#8a5a34', .45);
  const add = (geo, x, y, z, rx = 0, rz = 0) => { const o = malha(geo, pano, x, y, z); o.rotation.set(rx, 0, rz); o.userData.pano = 1; g.add(o); return o; };
  add(uvs(fofo(1.02, .2, .86, .07), 9, 3), 0, .25, 0);
  const as = add(uvs(fofo(.72, .2, .76, .085, .035, .02), 8, 8), 0, .41, .07); as.add(cordao(.7, .74, .09, .055, vivo), cordao(.7, .74, .09, -.055, vivo));
  const en = add(uvs(fofo(.76, .74, .2, .09, 0, .05), 8, 8), 0, .82, -.29, -.17);
  const vv = cordao(.74, .72, .1, 0, vivo); vv.rotation.x = Math.PI / 2; vv.position.z = .055; en.add(vv);
  add(uvs(fofo(1.0, .6, .13, .06), 9, 6), 0, .66, -.4, -.15);
  for (const l of [-1, 1]) {
    add(uvs(fofo(.2, .5, .84, .09, .015), 3, 6), l * .47, .42, .02, 0, -l * .05);
    for (const f of [-1, 1]) { const o = malha(new T.CylinderGeometry(.032, .018, .18, 20), pe, l * .4, .085, f * .33); o.rotation.set(f * .14, 0, -l * .14); g.add(o); }
  }
  // botões do encosto
  for (const x of [-.18, .18]) { const b = malha(new T.SphereGeometry(.022, 16, 10), vivo, x, .1, .142); b.scale.z = .5; en.add(b); }
  return {
    g, uni, de: -.62, ate: .66,
    raio: s => [V(-.56 + 1.12 * s, 1.55 + .42 * Math.sin(s * Math.PI * 9), 2), V(0, -.42, -1).normalize()],
    fora: V(.1, .55, 1), giro: [-.75, .35, .12, -.1, -.5], olho: [[0, 1.25, 3.5], [0, 1.15, 2.95], [0, 1.1, 2.75], [0, 1.2, 3.15], [0, 1.2, 3.35]], alvo: [0, .56, 0]
  };
}

/* ---------- Tapete ---------- */
function tapete() {
  const C = 2.1, L = 1.35, E = .022, g = new T.Group();
  const uni = uniformes(V(1, 0, 0), [[-.45, 0, .2, .2], [.35, 0, -.22, .17], [.62, 0, .33, .13], [-.1, 0, .42, .1]]);
  const mapa = tela(1024, 660, c => {
    const r = (x, y, w, h, k) => { c.fillStyle = k; c.fillRect(x, y, w, h); };
    r(0, 0, 1024, 660, '#22244A'); r(26, 26, 972, 608, '#FFF3CD'); r(44, 44, 936, 572, '#1c8f90'); r(66, 66, 892, 528, '#FFF3CD');
    for (let j = 0; j < 3; j++) for (let i = 0; i < 5; i++) {
      const x = 66 + 178.4 * (i + .5), y = 66 + 176 * (j + .5);
      [[78, '#22244A'], [62, '#FFF3CD'], [46, (i + j) % 2 ? '#1c8f90' : '#E9A23B'], [20, '#FFF3CD']].forEach(([t, k]) => { c.fillStyle = k; c.beginPath(); c.moveTo(x, y - t); c.lineTo(x + t, y); c.lineTo(x, y + t); c.lineTo(x - t, y); c.fill(); });
    }
  });
  mapa.colorSpace = T.SRGBColorSpace;
  const geo = new T.BoxGeometry(C, E, L, 260, 1, 1), pano = tecido('#ffffff', uni, { map: mapa, bumpMap: tela(256, 256, c => { for (let i = 0; i < 9000; i++) { const v = sorte() * 255 | 0; c.fillStyle = `rgb(${v},${v},${v})`; c.fillRect(sorte() * 256, sorte() * 256, 2, 2); } }), bumpScale: 1.2 });
  const o = new T.Mesh(geo, pano); o.userData.pano = 1; g.add(o);
  const base = geo.attributes.position.array.slice(); let antes = -1;
  // u = 0 enrolado, 1 aberto. O rolo afina conforme solta tapete.
  const abre = u => {
    if (Math.abs(u - antes) < 1e-4) return; antes = u;
    const N = 260, ds = C / N, solto = C * (.1 + .9 * u), px = [], py = [], an = [];
    let a = 0, x = 0, y = 0;
    for (let i = 0; i <= N; i++) {
      px.push(x); py.push(y); an.push(a);
      const s = i * ds;
      if (s > solto) { const r = Math.sqrt(.045 ** 2 + Math.max(0, C - s) * E * 1.25 / Math.PI); a += ds / r; }
      x += Math.cos(a) * ds; y += Math.sin(a) * ds;
    }
    const p = geo.attributes.position;
    for (let i = 0; i < p.count; i++) {
      const k = Math.round((base[i * 3] + C / 2) / ds), h = base[i * 3 + 1] + E / 2;
      p.setXYZ(i, px[k] - Math.sin(an[k]) * h - C / 2, py[k] + Math.cos(an[k]) * h + .004, base[i * 3 + 2]);
    }
    p.needsUpdate = true; geo.computeVertexNormals(); geo.computeBoundingSphere();
  };
  return {
    g, uni, abre, de: -1.12, ate: 1.12, chao: 1,
    raio: s => [V(-1.03 + 2.06 * s, 2, .5 * Math.sin(s * Math.PI * 11)), V(0, -1, 0)],
    fora: V(.15, .8, .75), giro: [-.5, -.28, -.15, .12, .35], olho: [[0, 2.2, 3.5], [0, 3.4, 3.1], [0, 3.3, 2.8], [0, 3.3, 3.0], [0, 3.6, 3.4]], alvo: [0, .05, 0]
  };
}

/* ---------- Carro ---------- */
function carro() {
  const g = new T.Group(), Z = .78;
  const lata = liso('#0b6a6b', .28, { clearcoat: 1, clearcoatRoughness: .12, metalness: .15, side: T.DoubleSide });
  const vidro = new T.MeshPhysicalMaterial({ color: '#bfe3e4', roughness: .05, transparent: true, opacity: .32, side: T.DoubleSide, depthWrite: false });
  const preto = liso('#1b1c30', .75, { side: T.DoubleSide }), forro = liso('#3a3c5e', .9, { side: T.DoubleSide }), cromo = liso('#d9dde0', .22, { metalness: .8 });
  // perfil lateral, da traseira para a frente
  const curva = (p, n = 24) => new T.SplineCurve(p.map(a => new T.Vector2(...a))).getPoints(n);
  const tras = curva([[-1.72, .3], [-1.8, .5], [-1.79, .78], [-1.72, .95]]), vtras = curva([[-1.72, .95], [-1.58, 1.22], [-1.4, 1.42]], 12),
    teto = curva([[-1.4, 1.42], [-1.1, 1.52], [-.5, 1.57], [.05, 1.53], [.3, 1.46]]), vfrente = curva([[.3, 1.46], [.62, 1.24], [.95, .99]], 12),
    capo = curva([[.95, .99], [1.3, .93], [1.62, .82], [1.8, .66], [1.84, .46], [1.76, .3]]);
  const roda = (s, x) => { s.lineTo(x + .37, .3); s.absarc(x, .3, .37, 0, Math.PI, false); };
  const lado = () => {
    const s = new T.Shape([...tras, ...vtras, ...teto, ...vfrente, ...capo]);
    roda(s, 1.14); roda(s, -1.14); return s;
  };
  const porta = r => { // vão da porta; r encolhe para dar a folga
    const p = new T.Path(); const a = -.42 + r, b = .72 - r, y = .34 + r;
    p.moveTo(a + .06, y); p.lineTo(b - .05, y); p.quadraticCurveTo(b, y, b, y + .06); p.lineTo(b, 1.0); p.quadraticCurveTo(b - .3, 1.3, b - .47, 1.4 - r); p.lineTo(a + .05, 1.45 - r); p.quadraticCurveTo(a, 1.45 - r, a, 1.4 - r); p.lineTo(a, y + .06); p.quadraticCurveTo(a, y, a + .06, y); return p;
  };
  const jan = () => { const p = new T.Path(); p.moveTo(-.33, .95); p.lineTo(.62, .95); p.quadraticCurveTo(.4, 1.22, .2, 1.33); p.lineTo(-.33, 1.38); p.closePath(); return p; };
  const janT = () => { const p = new T.Path(); p.moveTo(-1.38, .98); p.lineTo(-.53, .95); p.lineTo(-.53, 1.4); p.quadraticCurveTo(-1.0, 1.42, -1.2, 1.32); p.closePath(); return p; };
  const placa = (s, prof, mat, z) => { const o = new T.Mesh(new T.ExtrudeGeometry(s, { depth: prof, bevelEnabled: true, bevelSize: .012, bevelThickness: .012, bevelSegments: 3, curveSegments: 24 }), mat); o.position.z = z; return o; };
  const comBuracos = (s, ...b) => { s.holes.push(...b); return s; };
  const formaDe = p => new T.Shape(p.getPoints(20));
  g.add(placa(comBuracos(lado(), porta(0), janT()), .05, lata, Z - .05), placa(comBuracos(lado(), porta(0), janT()), .05, lata, -Z));
  // chapas de cima, ligando os dois lados
  const chapa = (pts, mat) => {
    const pos = [], idx = [], K = 8;
    pts.forEach((p, i) => { for (let k = 0; k <= K; k++) { const z = k / K * 2 - 1; pos.push(p.x + 0, p.y + .02 * (1 - z * z), z * (Z - .01)); if (i && k) { const b = i * (K + 1) + k, a = b - K - 1; idx.push(a - 1, a, b, a - 1, b, b - 1); } } });
    const q = new T.BufferGeometry(); q.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); q.setIndex(idx); q.computeVertexNormals(); return new T.Mesh(q, mat);
  };
  g.add(chapa(tras, lata), chapa(vtras, vidro), chapa(teto, lata), chapa(vfrente, vidro), chapa(capo, lata));
  for (const z of [Z - .03, -Z + .03]) g.add(malha(new T.ShapeGeometry(formaDe(janT())), vidro, 0, 0, z));
  // portas com dobradiça na frente
  const folha = l => {
    const d = new T.Group(); d.position.set(.72, 0, l * Z);
    const f = placa(comBuracos(formaDe(porta(.014)), jan()), .05, lata, l > 0 ? -.05 : 0); f.position.x = -.72; d.add(f);
    d.add(malha(new T.ShapeGeometry(formaDe(jan())), vidro, -.72, 0, -l * .025));
    d.add(malha(fofo(.92, .42, .05, .02, 0, .012, 8), forro, -.56, .62, -l * .075), malha(fofo(.42, .05, .08, .02, 0, 0, 6), preto, -.6, .74, -l * .11), malha(fofo(.17, .03, .03, .012, 0, 0, 5), cromo, -1.0, .84, l * .03));
    g.add(d); return d;
  };
  const dobra = folha(1); folha(-1);
  for (const l of [-1, 1]) {
    g.add(malha(fofo(.09, .1, .17, .04, 0, 0, 8), lata, .66, 1.03, l * (Z + .09)));
    const f = malha(new T.SphereGeometry(.12, 24, 16), liso('#fffbe9', .1, { clearcoat: 1, emissive: '#fff1c2', emissiveIntensity: .35 }), 1.72, .7, l * .55); f.scale.set(.55, .62, 1.15); g.add(f);
    const t = malha(fofo(.05, .2, .2, .02, 0, 0, 6), liso('#c8372d', .25, { clearcoat: 1 }), -1.77, .76, l * .6); g.add(t);
    for (const x of [-1.14, 1.14]) {
      const r = new T.Group(); r.position.set(x, .3, l * .69);
      const pn = malha(new T.TorusGeometry(.225, .085, 18, 48), liso('#17182a', .85)), aro = malha(new T.CylinderGeometry(.17, .17, .1, 40), cromo); aro.rotation.x = Math.PI / 2; pn.scale.z = 1.05;
      r.add(pn, aro);
      for (let i = 0; i < 5; i++) { const b = malha(new T.CylinderGeometry(.03, .03, .112, 18), preto, Math.cos(i * 1.257) * .1, Math.sin(i * 1.257) * .1); b.rotation.x = Math.PI / 2; r.add(b); }
      g.add(r);
      const cx = malha(new T.CylinderGeometry(.37, .37, .3, 32, 1, true, Math.PI / 2, Math.PI), preto, x, .3, l * .6); cx.rotation.x = Math.PI / 2; cx.rotation.y = 0; g.add(cx);
    }
  }
  g.add(malha(fofo(.1, .16, 1.42, .04, 0, 0, 8), preto, 1.8, .37), malha(fofo(.1, .16, 1.42, .04, 0, 0, 8), preto, -1.76, .37), malha(new T.BoxGeometry(2.0, .05, 1.44), preto, -.05, .28));
  g.add(malha(fofo(.34, .3, 1.4, .1, 0, 0, 10), forro, .84, .84));
  const vol = malha(new T.TorusGeometry(.16, .02, 12, 40), preto, .56, .92, .36); vol.rotation.set(0, Math.PI / 2 - .0, 0); vol.rotation.z = .35; g.add(vol);
  // bancos: é aqui que a limpeza acontece
  const eixo = V(.72, -.69, 0).normalize();
  const uni = uniformes(eixo, [[.14, .63, .42, .13], [-.17, .98, .3, .12], [.24, .62, .24, .08], [-.12, .8, .5, .07]]);
  const pano = tecido('#e6dcc0', uni), lateral = tecido('#c9bd9c', uni);
  const banco = (x, z, s = 1) => {
    const b = (geo, m, X, Y, Zz, r = 0) => { const o = malha(geo, m, X, Y, Zz); o.rotation.z = r; if (z > 0 && x > -.5) o.userData.pano = 1; g.add(o); };
    b(uvs(fofo(.52, .17, .36 * s, .07, .015), 6, 5), pano, x + .14, .54, z, .1);
    b(uvs(fofo(.15, .58, .36 * s, .065, 0, 0), 3, 7), pano, x - .17, .86, z, .2);
    for (const l of [-1, 1]) { b(fofo(.48, .2, .085, .04), lateral, x + .13, .55, z + l * .21 * s, .1); b(fofo(.16, .5, .085, .04), lateral, x - .155, .84, z + l * .21 * s, .2); }
    b(fofo(.1, .17, .24, .045), pano, x - .27, 1.24, z, .2);
  };
  banco(0, .37); banco(0, -.37); banco(-.92, .3, 1.3); banco(-.92, -.3, 1.3);
  g.scale.setScalar(.98);
  return {
    g, uni, abre: u => { dobra.rotation.y = 1.18 * u; }, de: -1.02, ate: -.1,
    raio: s => { const zz = .37 + .13 * Math.sin(s * Math.PI * 9); return s < .5 ? [V(.5, 1.12 - .9 * s, zz), V(-1, 0, 0)] : [V(-.02 + .82 * (s - .5), 1.05, zz), V(0, -1, 0)]; },
    fora: V(.45, .55, 1), giro: [-.55, -.12, .02, .06, -.45], olho: [[0, 1.9, 7.4], [.05, 1.5, 3.7], [.05, 1.45, 3.2], [.05, 1.55, 3.4], [0, 1.9, 7.2]], alvo: [0, .72, 0], alvoPerto: [.08, .8, .2]
  };
}

/* ---------- Ferramentas ---------- */
function bico() {
  const g = new T.Group(), acrilico = new T.MeshPhysicalMaterial({ color: '#dff3f2', roughness: .06, transparent: true, opacity: .42, side: T.DoubleSide, depthWrite: false });
  const s = new T.Shape(); s.moveTo(-.17, 0); s.lineTo(.17, 0); s.lineTo(.17, .03); s.lineTo(.045, .26); s.lineTo(-.045, .26); s.lineTo(-.17, .03); s.closePath();
  const c = new T.Mesh(new T.ExtrudeGeometry(s, { depth: .05, bevelEnabled: true, bevelSize: .008, bevelThickness: .008, bevelSegments: 2 }), acrilico); c.rotation.x = Math.PI / 2; c.position.y = .025; g.add(c);
  const pr = liso('#1b1c30', .5), boca = malha(fofo(.36, .07, .03, .012, 0, 0, 6), pr, 0, 0, .012); g.add(boca);
  const cabo = malha(new T.CylinderGeometry(.046, .052, .3, 24), pr, 0, 0, .39); cabo.rotation.x = Math.PI / 2; g.add(cabo);
  const an = malha(new T.CylinderGeometry(.058, .058, .05, 24), liso('#E9A23B', .4), 0, 0, .29); an.rotation.x = Math.PI / 2; g.add(an);
  // mangueira sanfonada
  const cv = new T.CatmullRomCurve3([V(0, 0, .52), V(0, .1, .78), V(.12, .42, 1.0), V(.42, .95, 1.05), V(.8, 1.7, .9), V(1.1, 2.6, .8)]);
  const tb = new T.TubeGeometry(cv, 260, .05, 14), p = tb.attributes.position, q = V();
  for (let i = 0; i <= 260; i++) { const m = cv.getPointAt(i / 260), k = i % 4 < 2 ? 1.1 : .9; for (let j = 0; j <= 14; j++) { const a = i * 15 + j; q.fromBufferAttribute(p, a).sub(m).multiplyScalar(k).add(m); p.setXYZ(a, q.x, q.y, q.z); } }
  tb.computeVertexNormals(); g.add(new T.Mesh(tb, liso('#2a2b45', .55))); return g;
}
function borrifador() {
  const g = new T.Group(), br = liso('#fffdf4', .35), ma = liso('#22244A', .45);
  g.add(malha(new T.LatheGeometry([[0, 0], [.1, 0], [.115, .02], [.115, .24], [.1, .3], [.045, .36], [.04, .42], [0, .42]].map(a => new T.Vector2(...a)), 40), br), malha(new T.CylinderGeometry(.1165, .1165, .13, 40, 1, true), liso('#1c8f90', .5), 0, .14));
  g.add(malha(new T.CylinderGeometry(.05, .05, .06, 24), ma, 0, .44), malha(fofo(.24, .08, .08, .03, 0, 0, 8), ma, -.05, .51));
  const b = malha(new T.CylinderGeometry(.018, .025, .05, 16), liso('#E9A23B', .4), -.19, .51); b.rotation.z = Math.PI / 2; g.add(b);
  const gt = malha(fofo(.03, .13, .04, .012, 0, 0, 5), ma, -.11, .43); gt.rotation.z = -.35; g.add(gt); return g;
}

/* ---------- Palco ---------- */
window.Cena3D = function (canvas) {
  const R = new T.WebGLRenderer({ canvas, alpha: true, antialias: true });
  R.toneMapping = T.NeutralToneMapping; R.toneMappingExposure = 1.05; R.shadowMap.enabled = true; R.shadowMap.type = T.PCFShadowMap;
  const S = new T.Scene(), cam = new T.PerspectiveCamera(30, 1, .1, 40);
  const pm = new T.PMREMGenerator(R); S.environment = pm.fromScene(new RoomEnvironment(), .04).texture; S.environmentIntensity = .55;
  const sol = new T.DirectionalLight('#fff3dc', 2.6); sol.position.set(-2.4, 4.6, 3.4); sol.castShadow = true; sol.shadow.mapSize.set(1536, 1536); sol.shadow.radius = 5; sol.shadow.bias = -.0004; sol.shadow.normalBias = .02;
  Object.assign(sol.shadow.camera, { left: -2.4, right: 2.4, top: 2.4, bottom: -2.4, near: 1, far: 12 }); S.add(sol);
  const chao = new T.Mesh(new T.PlaneGeometry(14, 14), new T.ShadowMaterial({ color: '#5a3f08', opacity: .26 })); chao.rotation.x = -Math.PI / 2; chao.receiveShadow = true; S.add(chao);

  const ferr = bico(), spray = borrifador();
  const MAX = 420, espuma = new T.InstancedMesh(new T.IcosahedronGeometry(1, 2), liso('#ffffff', .25, { clearcoat: .6, sheen: 0 }), MAX);
  const gotas = new T.InstancedMesh(new T.IcosahedronGeometry(1, 1), liso('#8fd3d4', .1, { transparent: true, opacity: .8 }), 70);
  const po = new T.InstancedMesh(new T.IcosahedronGeometry(1, 0), liso('#5b4326', .9), 46);
  [espuma, gotas, po].forEach(o => { o.frustumCulled = false; });
  const FAZ = { poltrona, tapete, carro }, feitas = {}, M = new T.Matrix4(), Q = new T.Quaternion(), E = V(), P = V();

  function monta(nome) {
    semente = 11;
    const o = FAZ[nome](); o.abre?.(1); o.g.updateMatrixWorld(true);
    const inv = o.g.matrixWorld.clone().invert(), panos = [];
    o.g.traverse(m => {
      if (!m.isMesh) return;
      m.castShadow = !m.material.transparent; m.receiveShadow = true;
      if (m.userData.pano) { const f = m.geometry.userData.bruta, b = f ? new T.Mesh(f()) : m; if (f) b.matrixWorld.copy(m.matrixWorld); panos.push(b); }
      const p = m.geometry.attributes.position, a = new Float32Array(p.count * 3); M.multiplyMatrices(inv, m.matrixWorld);
      for (let i = 0; i < p.count; i++) P.fromBufferAttribute(p, i).applyMatrix4(M).toArray(a, i * 3);
      m.geometry.setAttribute('aRef', new T.BufferAttribute(a, 3));
    });
    // caminho do bico: raios contra o tecido em repouso (espaço da peça)
    const rc = new T.Raycaster(), bate = (s, d) => {
      rc.set(s.clone().applyMatrix4(o.g.matrixWorld), d.clone().transformDirection(o.g.matrixWorld));
      const h = rc.intersectObjects(panos, false)[0]; if (!h) return null;
      return { p: h.point.clone().applyMatrix4(inv), n: h.face.normal.clone().transformDirection(h.object.matrixWorld).transformDirection(inv) };
    };
    o.cam = []; let ult = null;
    for (let i = 0; i <= 160; i++) { ult = bate(...o.raio(i / 160))?.p || ult; o.cam.push(ult); }
    const pri = o.cam.find(Boolean); o.cam = o.cam.map(p => p || pri);
    // espuma: pontos espalhados onde o bico alcança
    o.bolhas = [];
    for (let t = 0; o.bolhas.length < MAX && t < MAX * 5; t++) {
      const [s, d] = o.raio(sorte()); s.x += (sorte() - .5) * (nome === 'carro' ? .05 : .2); if (nome === 'poltrona') s.y = 1.08 + sorte() * 1.05; else if (nome === 'tapete') s.z = (sorte() - .5) * 1.25; else s.z = .37 + (sorte() - .5) * .34;
      const h = bate(s, d); if (h) o.bolhas.push({ p: h.p.addScaledVector(h.n, .006), r: .008 + sorte() ** 3 * .034, a: sorte() });
    }
    panos.forEach(b => { if (!b.userData.pano) b.geometry.dispose(); });
    o.nod = o.uni.uNodoas.value.map(n => V(n.x, n.y, n.z));
    const eu = new T.Group(); eu.add(o.g); o.eu = eu; return o;
  }

  const chave = (v, t) => { const i = Math.min(v.length - 2, Math.floor(t)), f = passo(0, 1, t - i); return Array.isArray(v[0]) ? v[i].map((a, k) => a + (v[i + 1][k] - a) * f) : v[i] + (v[i + 1] - v[i]) * f; };
  let at = null, alvo = 0, t = 0, puxa = 0, puxaV = 0, entra = 1, W = 0, H = 0, fator = 1, ant = 0;

  function quadro(tempo, dt) {
    const o = at, u = o.uni;
    // t vai de 0 a 4, uma unidade por etapa
    o.abre?.(o.chao ? passo(.05, .8, t) : passo(.25, 1, t) - passo(3.9, 4, t) * 1);
    const ext = lim((t - 3.05) / .82), frente = ext <= 0 ? -9 : o.de + (o.ate - o.de) * ext;
    u.uFrente.value = ext >= 1 ? 9 : frente; u.uSujo.value = 1 - .22 * passo(1.2, 2, t); u.uMancha.value = 1 - .72 * passo(2.25, 2.95, t); u.uMolhado.value = passo(1.2, 1.8, t);
    const pulo = 1 - Math.pow(1 - entra, 3), fim = Math.sin(lim((t - 3.88) / .12) * Math.PI) * .03;
    o.eu.scale.setScalar(Math.max(.001, pulo) * (1 + fim)); o.eu.rotation.y = chave(o.giro, t) + puxa + (1 - pulo) * 1.4 + Math.sin(tempo * .5) * .025;

    // espuma cresce, some na passagem do bico
    const cresce = passo(1.02, 1.85, t), n = o.bolhas.length;
    espuma.visible = cresce > 0 && ext < 1;
    if (espuma.visible) {
      for (let i = 0; i < MAX; i++) {
        const b = o.bolhas[i % n], ja = ext > 0 && b.p.dot(u.uEixo.value) < frente + .02, k = i < n && !ja ? passo(b.a * .7, b.a * .7 + .3, cresce) * (1 - .35 * passo(2.3, 3, t)) : 0;
        E.setScalar(b.r * k * (1 + .08 * Math.sin(tempo * 2.4 + i))); M.compose(b.p, Q.identity(), E); espuma.setMatrixAt(i, M);
      }
      espuma.instanceMatrix.needsUpdate = true;
    }
    // borrifador vai de mancha em mancha
    const sp = passo(1.96, 2.15, t) * (1 - passo(2.85, 3, t)); spray.visible = gotas.visible = sp > .01;
    if (sp > .01) {
      const f = lim((t - 2.1) / .75) * (o.nod.length - 1), i = Math.min(o.nod.length - 2, Math.floor(f)), al = P.copy(o.nod[i]).lerp(o.nod[i + 1], passo(.3, .9, f - i)).clone();
      const pos = al.clone().addScaledVector(o.fora.clone().add(V(.75 * (1 - passo(.1, .5, al.x)), .1, 0)).normalize(), .62 + (1 - sp) * 1.4); spray.position.copy(pos).add(V(.1, -.42, 0)); spray.rotation.z = .28; spray.rotation.y = Math.atan2(pos.z - al.z, pos.x - al.x) * -.6;
      spray.updateMatrix(); const boca = V(-.23, .51, 0).applyMatrix4(spray.matrix);
      for (let k = 0; k < 70; k++) {
        const v = (tempo * 1.5 + k / 70 * 3) % 1, a = k * 2.4, ab = .085 * v * Math.sqrt((k * .618) % 1);
        P.copy(boca).lerp(al, v); P.x += Math.cos(a) * ab; P.y += Math.sin(a) * ab; P.z += Math.sin(a * 1.7) * ab;
        E.setScalar(.0075 * sp * (1 - v * .4)); M.compose(P, Q.identity(), E); gotas.setMatrixAt(k, M);
      }
      gotas.instanceMatrix.needsUpdate = true;
    }
    // bico extrator
    const eb = passo(2.92, 3.06, t) * (1 - passo(3.87, 3.97, t)); ferr.visible = po.visible = eb > .01;
    if (eb > .01) {
      const f = ext * 160, i = Math.min(159, Math.floor(f)), c = V().lerpVectors(o.cam[i], o.cam[i + 1], f - i), dir = o.fora.clone().normalize();
      ferr.position.copy(c).addScaledVector(dir, .02 + (1 - eb) * 1.8); ferr.quaternion.setFromUnitVectors(V(0, 0, 1), dir); ferr.scale.setScalar(o.chao ? 1.25 : at === feitas.carro ? .72 : 1);
      for (let k = 0; k < 46; k++) {
        const v = (tempo * 1.1 + k / 46 * 2) % 1, a = k * 2.4 + v * 2, r = (1 - v) * (.12 + .1 * ((k * .618) % 1));
        P.copy(ferr.position).addScaledVector(dir, v * .2); P.x += Math.cos(a) * r; P.y += Math.abs(Math.sin(a)) * r * .5; P.z += Math.sin(a) * r * .6;
        E.setScalar((ext > 0 && ext < 1 ? 1 : 0) * .0085 * (1 - v * .5)); M.compose(P, Q.identity(), E); po.setMatrixAt(k, M);
      }
      po.instanceMatrix.needsUpdate = true;
    }
    const e = chave(o.olho, t), perto = o.alvoPerto ? passo(.2, 1, t) * (1 - passo(3.3, 4, t)) : 0, al = o.alvo.map((a, i) => a + ((o.alvoPerto?.[i] ?? a) - a) * perto);
    cam.position.set(al[0] + (e[0] - al[0]) * fator, al[1] + (e[1] - al[1]) * fator, al[2] + (e[2] - al[2]) * fator); cam.lookAt(...al);
    R.render(S, cam);
  }

  const api = {
    // etapa contínua de 0 a 4
    vai(v) { alvo = lim(v, 0, 3.9999); },
    ja() { t = alvo; entra = 1; at && quadro(0, 0); },
    peca(nome) {
      const nova = feitas[nome] ||= monta(nome); if (nova === at) return;
      if (at) S.remove(at.eu); at = nova; at.eu.add(espuma, gotas, po, ferr, spray); [ferr, spray].forEach(f => f.traverse(m => { if (m.isMesh) m.castShadow = !m.material.transparent; })); S.add(at.eu); entra = 0; puxa = 0;
    },
    tamanho(w, h) {
      if (!w || !h || (w === W && h === H)) return; W = w; H = h; R.setPixelRatio(Math.min(2, devicePixelRatio)); R.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); fator = Math.max(1, 1.02 / cam.aspect); at && quadro(ant / 1e3, 0);
    },
    gira(d) { puxaV += d; puxa += d; },
    anima(ms) { const dt = Math.min(.05, (ms - ant) / 1e3); ant = ms; t += (alvo - t) * (1 - Math.exp(-dt * 7)); entra = Math.min(1, entra + dt * 1.6); if (!api.segura) puxa *= Math.exp(-dt * 1.6); quadro(ms / 1e3, dt); }
  };
  return api;
};
