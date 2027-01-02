#!/usr/bin/env python3
"""Gera landing pages de demonstração (EN/PT) a partir de um JSON de negócios.

Uso: python3 gerar_demo.py exemplos.json saida
Campos: slug, nicho (limpeza|reforma|beleza), nome, cidade, telefone (+1...).
Opcionais: whatsapp, endereco, nota, avaliacoes, servicos [[en, pt], ...].
Nota e avaliações só aparecem se forem informadas: nunca invente esses dados.
"""
import html, json, pathlib, re, sys

NICHOS = {
 "limpeza": dict(cor="#0b5d5e", claro="#e6f1ef", acento="#ffd166",
  h=("Come home to a clean house.", "Chegue em casa e encontre tudo limpo."),
  p=("House cleaning in {c}. Tell us the size of your home and get a quote by message.",
     "Limpeza residencial em {c}. Conte o tamanho da casa e receba o orçamento por mensagem."),
  s=[("Regular cleaning","Limpeza recorrente"),("Deep cleaning","Limpeza pesada"),("Move in / move out","Mudança"),("Post-construction","Pós-obra")],
  arte='<path d="M60 190 200 70l140 120v170H60z" fill="#fff"/><path d="M40 200 200 62l160 138" fill="none" stroke="var(--a)" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/><rect x="165" y="255" width="70" height="105" rx="4" fill="var(--c)"/><rect x="90" y="220" width="52" height="52" rx="4" fill="var(--l)"/><rect x="258" y="220" width="52" height="52" rx="4" fill="var(--l)"/>'),
 "reforma": dict(cor="#243447", claro="#eceff2", acento="#ff8a3d",
  h=("The remodel you keep putting off.", "A reforma que você vive adiando."),
  p=("Remodeling in {c}. Send a few photos of the space and we will talk about your project.",
     "Reformas em {c}. Envie fotos do espaço e conversamos sobre o seu projeto."),
  s=[("Kitchens","Cozinhas"),("Bathrooms","Banheiros"),("Flooring and tile","Pisos e revestimentos"),("Painting","Pintura")],
  arte='<rect x="50" y="70" width="300" height="290" fill="#fff"/><path d="M50 215h300M200 70v290" stroke="var(--c)" stroke-width="6"/><rect x="50" y="70" width="150" height="145" fill="var(--a)"/><path d="M200 360V250h90" fill="none" stroke="var(--c)" stroke-width="6"/><path d="M290 250a90 90 0 0 1-90 90" fill="none" stroke="var(--c)" stroke-width="3" stroke-dasharray="7 7"/><path d="M50 40h300M50 30v20M350 30v20" stroke="#fff" stroke-width="4"/>'),
 "beleza": dict(cor="#5b2338", claro="#f6ebe8", acento="#f2a98f",
  h=("Your hair, in good hands.", "Seu cabelo em boas mãos."),
  p=("Hair and beauty in {c}. Message us with a photo of the look you want and book your time.",
     "Cabelo e beleza em {c}. Mande uma foto do que você quer e marque seu horário."),
  s=[("Cut and style","Corte e finalização"),("Color and highlights","Cor e mechas"),("Smoothing","Alisamento"),("Nails and brows","Unhas e sobrancelhas")],
  arte='<ellipse cx="200" cy="200" rx="125" ry="165" fill="#fff"/><ellipse cx="200" cy="200" rx="103" ry="143" fill="var(--a)"/><clipPath id="k"><ellipse cx="200" cy="200" rx="103" ry="143"/></clipPath><g clip-path="url(#k)"><path d="M130 300c0-120 20-190 80-190s70 60 50 110 20 70 10 120" fill="none" stroke="var(--c)" stroke-width="18" stroke-linecap="round"/><path d="M165 318c-8-90 10-160 48-165s36 40 22 75 14 60 6 100" fill="none" stroke="var(--c)" stroke-width="10" stroke-linecap="round"/></g>'),
}

CSS = """*{box-sizing:border-box}body{margin:0;font:18px/1.55 "Avenir Next","Segoe UI",system-ui,sans-serif;color:#1c1c1c;background:#fff}
a{color:inherit}.w{max-width:1120px;margin:auto;padding:0 24px}[data-l=en] .pt,[data-l=pt] .en{display:none}
.demo{background:#1c1c1c;color:#fff;font-size:14px;text-align:center;padding:8px 16px}
.top{background:var(--c);color:#fff}header{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:20px 0}
header b{font-size:21px;line-height:1.2}button{font:inherit;font-size:15px;background:none;color:#fff;border:1px solid #ffffff80;border-radius:6px;padding:9px 14px;cursor:pointer}
.hero{display:grid;grid-template-columns:1.25fr 1fr;gap:48px;align-items:center;padding:48px 0 72px}
h1{font-size:clamp(38px,6vw,68px);line-height:1.04;letter-spacing:-.02em;margin:0 0 20px;text-wrap:balance}h2{font-size:clamp(28px,4vw,42px);line-height:1.12;margin:0 0 28px;text-wrap:balance}
.hero p{font-size:20px;max-width:34em;margin:0 0 28px}.hero svg{width:100%;max-height:400px}
.cta{display:flex;flex-wrap:wrap;gap:12px}.b{display:inline-block;padding:15px 24px;border-radius:6px;font-weight:600;text-decoration:none;background:var(--a);color:#1c1c1c}.b.o{background:none;color:inherit;border:1px solid currentColor}
.nota{margin-top:22px;font-size:16px}section{padding:72px 0}.sv{list-style:none;margin:0;padding:0}.sv li{border-top:1px solid #0003;padding:20px 0;font-size:clamp(21px,3vw,28px)}.sv li:last-child{border-bottom:1px solid #0003}
.fim{background:var(--l)}.fim p{max-width:36em;margin:0 0 24px}footer{padding:28px 0;font-size:15px}:focus-visible{outline:3px solid var(--a);outline-offset:3px}
@media(max-width:760px){.hero{grid-template-columns:1fr;gap:28px;padding:24px 0 48px}.hero svg{max-height:240px}section{padding:52px 0}}"""

def bi(par, tag="span"):
    return "".join(f'<{tag} class="{l}" lang="{l}">{html.escape(t)}</{tag}>' for l, t in zip(("en", "pt"), par))

def pagina(d):
    n = NICHOS[d["nicho"]]
    nome, cidade = html.escape(d["nome"]), d["cidade"]
    tel = "+" + re.sub(r"\D", "", d["telefone"])
    zap = re.sub(r"\D", "", d["whatsapp"]) if d.get("whatsapp") else None
    sub = tuple(t.format(c=cidade) for t in n["p"])
    bot = (f'<a class="b" href="https://wa.me/{zap}">{bi(("Message on WhatsApp","Chamar no WhatsApp"))}</a>' if zap else "")
    bot += f'<a class="b{" o" if zap else ""}" href="tel:{tel}">{bi(("Call ","Ligar "))}{html.escape(d["telefone"])}</a>'
    nota = ""
    if d.get("nota") and d.get("avaliacoes"):
        nota = f'<div class="nota">{bi((f"{d["nota"]} out of 5 on Google, {d["avaliacoes"]} reviews", f"{d["nota"]} de 5 no Google, {d["avaliacoes"]} avaliações"))}</div>'
    serv = "".join(f"<li>{bi(s)}</li>" for s in d.get("servicos") or n["s"])
    return f"""<!DOCTYPE html>
<html lang="en" data-l="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>{nome} | Demo</title>
<style>:root{{--c:{n["cor"]};--l:{n["claro"]};--a:{n["acento"]}}}{CSS}</style></head><body>
<div class="demo">{bi(("Design proposal. This is not the official website of this business.","Proposta de site. Esta não é a página oficial deste negócio."))}</div>
<div class="top"><div class="w"><header><b>{nome}</b><button type="button" id="l">Português</button></header>
<div class="hero"><div><h1>{bi(n["h"])}</h1><p>{bi(sub)}</p><div class="cta">{bot}</div>{nota}</div>
<svg viewBox="0 0 400 400" aria-hidden="true">{n["arte"]}</svg></div></div></div>
<section><div class="w"><h2>{bi(("What we do","O que fazemos"))}</h2><ul class="sv">{serv}</ul></div></section>
<section class="fim"><div class="w"><h2>{bi(("Talk to us today","Fale com a gente hoje"))}</h2>
<p>{bi(("Tell us what you need and where you are.","Conte o que você precisa e onde você está."))}</p><div class="cta">{bot}</div></div></section>
<footer><div class="w">{nome}, {html.escape(d.get("endereco") or cidade)}</div></footer>
<script>const r=document.documentElement,b=document.getElementById("l");b.onclick=()=>{{const p=r.dataset.l=="en";r.dataset.l=r.lang=p?"pt":"en";b.textContent=p?"English":"Português"}}</script>
</body></html>"""

if __name__ == "__main__":
    dados, saida = json.loads(pathlib.Path(sys.argv[1]).read_text("utf-8")), pathlib.Path(sys.argv[2])
    saida.mkdir(parents=True, exist_ok=True)
    for d in dados:
        if not re.fullmatch(r"[a-z0-9-]+", d["slug"]): sys.exit(f"slug inválido: {d['slug']}")
        (saida / f"{d['slug']}.html").write_text(pagina(d), "utf-8")
        print(d["slug"])
