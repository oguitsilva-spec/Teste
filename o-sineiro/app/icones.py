"""Põe o ícone do jogo nos projetos do Android, do iPhone e do computador. Rode depois de `npx cap add`."""
from pathlib import Path
from PIL import Image
A = Path(__file__).parent; ic = Image.open(A/'icone.png').convert('RGBA')
(A/'saida').mkdir(exist_ok=True); ic.save(A/'saida/icone.ico', sizes=[(n, n) for n in (16, 32, 48, 64, 128, 256)])
n = 0
for p in (A/'android/app/src/main/res').glob('mipmap-*/ic_launcher*.png'):
    w = Image.open(p).width; t = ic.resize((w, w), Image.LANCZOS)
    if 'foreground' in p.name:                       # o Android corta as beiradas: o desenho fica no miolo
        t = Image.new('RGBA', (w, w), (33, 27, 40, 255)); m = round(w*.72); t.alpha_composite(ic.resize((m, m), Image.LANCZOS), ((w-m)//2,)*2)
    t.save(p); n += 1
for p in (A/'ios').glob('App/App/Assets.xcassets/AppIcon.appiconset/*.png'):
    w = Image.open(p).width; ic.convert('RGB').resize((w, w), Image.LANCZOS).save(p); n += 1
print(n, 'ícones trocados')
