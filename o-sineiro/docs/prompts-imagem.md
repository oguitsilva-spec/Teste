# O Sineiro: prompts de imagem

Dec 22, 2026 · @Guilherme

Todas as imagens saem do ChatGPT, em duas etapas: primeiro o visual de Bento, Brasa e dos cenários, depois as peças que entram no jogo.

## Ordem de uso

1. **Abra uma conversa nova** e cole o estilo base.
2. **Gere Bento e Brasa** (prompts 1 e 2) até gostar dos dois. Todo o resto copia o visual deles.
3. **Gere as outras referências** (prompts 3 a 7).
4. **Gere as peças do jogo** (prompts 8 a 13), sempre com a imagem aprovada anexada.
5. **Baixe os arquivos originais em PNG.** Print da tela perde qualidade.

Se a conversa ficar longa e o estilo começar a mudar, abra outra, cole o estilo base e anexe as imagens aprovadas de Bento e Brasa.

## Estilo base

Este bloco define o visual do jogo. Os prompts do ChatGPT mandam seguir este estilo, então cole-o uma vez no começo da conversa. Os prompts estão em inglês porque os modelos de imagem costumam obedecer melhor.

```
I am making an original mobile action RPG called "O Sineiro" (The Bell Ringer). Keep this art style in every image of this conversation:

STYLE: 16-bit era pixel art, crisp square pixels on one consistent grid, no blur, no gradients, no anti-aliasing, no photorealism. Dark selective outlines, 3 to 4 tones per material, strong readable silhouettes at small size.
MOOD: melancholic, quiet, lonely, a small human against something ancient and enormous.
LIGHT: dusk, one warm light source from the upper left.
PALETTE: night violet #17151C, stone gray #5D5863, dusty mauve #7C6A86, muted blue #4D82B8, bell gold #F2C14E, ember orange #FF6B2C, water blue #3F8FD0. Gold is reserved for bells and important objects. Orange is reserved for fire.
RULES: original characters only, no text, no logos, no watermark, no interface.

Reply only "ready" and wait for my first image request.
```

## Referências visuais

Use todos na mesma conversa, nesta ordem. A partir do segundo, anexe a imagem aprovada de Bento quando ele aparecer.

### 1. Bento, folha de personagem

```
Create a character reference sheet of Bento, the hero.

Bento is a bell ringer in his early twenties from a mountain village: slim, tired but determined eyes, messy dark brown hair, light brown skin. He wears a muted blue wool coat with a high collar, dark blue trousers, worn leather boots and a rope belt. He carries a long wooden hammer whose head is a small golden bell.

Show the same character four times in one row, full body, same height, standing relaxed: front view, three-quarter view, side view, back view. Proportions: about 3 heads tall, large readable head. Plain flat light gray background, even spacing, nothing else in the image. Landscape format.
```

### 2. Brasa, folha do gigante

```
Create a creature reference sheet of Brasa, the first giant.

Brasa is an ancient guardian born from the first campfire in the world: a towering hunched humanoid made of cracked volcanic rock, huge heavy forearms, short thick legs, small head sunk between the shoulders, two golden eyes. Fire burns inside the cracks and along the back and shoulders. It looks sad and old, not evil. In the center of the chest there is a small round golden core shaped like a bell.

Show two full-body versions side by side, same pose, three-quarter view. LEFT: burning, orange fire in the cracks, core hidden behind flames. RIGHT: extinguished, cold gray wet rock, steam rising, golden core clearly visible. Plain flat light gray background. Landscape format.
```

### 3. Bento e Brasa, escala

```
Using the attached Bento and Brasa, create a scale image: Bento seen from behind, very small in the lower part of the image, holding his bell hammer, facing Brasa, who is about eight times taller and fills most of the frame. Dusk, embers in the air, circular stone arena. Keep both designs exactly as attached. Portrait format.
```

### 4. Velho Anselmo e a fogueira

```
Create a character image of Old Anselmo, the village storyteller: about 75 years old, short white beard, light brown skin, worn mauve cloak, sitting on a log beside a small campfire, one hand raised as if telling a story. Same proportions and pixel size as Bento. Show two versions side by side. LEFT: fire lit, warm light, lively expression. RIGHT: fire out, cold light, empty gaze, hand resting on his lap. Plain flat light gray background. Landscape format.
```

### 5. A vila, vista de cima

```
Create an in-game exploration scene of a small mountain village at dusk, seen from a high top-down three-quarter camera, like a classic 16-bit role-playing game map. Straight horizontal and vertical layout, no perspective lines, no horizon.

Three stone houses with slate roofs, a central square with a campfire, a few pine trees, low stone walls around the village, a path leaving north through a closed stone gate. Three bell-shaped standing stones of clearly different sizes: small, medium and large. Empty and quiet, no people. Landscape format.
```

### 6. A arena, visão isométrica

```
Create an in-game battle arena, isometric camera at a fixed 45 degree angle, no horizon. A wide circular floor of cracked dark volcanic stone surrounded by a ring of broken pillars, low in the front and tall in the back. Three round pools of clear blue water set into the floor, well separated. Faint glowing ember lines in the cracks. The center is empty and flat so characters can fight there. No characters. Landscape format.
```

### 7. Capa para teste de anúncio

```
Create a vertical key art illustration for the game, using the attached Bento and Brasa. Bento stands small on a cliff in the lower third, bell hammer raised. Behind him, Brasa rises out of the smoke, filling the upper two thirds, golden eyes looking down with sadness. A faint red ribbon floats in the wind near Bento. Leave calm dark space in the top 20 percent for a title. More detailed pixel art than the in-game images, same palette. Portrait format, no text.
```

## Peças do jogo no ChatGPT

O fundo verde ou magenta serve para recortar a imagem depois, então não aceite fundo com textura, sombra ou degradê.

### 8. Bento em cinco direções

Anexe a folha aprovada de Bento. As três direções que faltam são espelhadas depois.

```
Using the attached Bento as the exact design, create a game sprite sheet with 5 full-body standing poses in one single row, evenly spaced, same size, feet on the same line. High three-quarter game camera looking slightly down. Directions in order:
1. facing the viewer
2. facing diagonally toward the viewer and to the right
3. facing right
4. facing diagonally away and to the right
5. facing away, back visible
Same face, coat, hair and bell hammer in every pose. Pixel art, large clean square pixels, maximum 16 colors, no anti-aliasing. Solid flat pure green #00FF00 background, no shadow, no lines between poses, no text. Landscape format.
```

### 9. Bento andando

Gere uma direção por vez. Troque o trecho entre colchetes por `facing right`, `facing the viewer` e `facing away, back visible`.

```
Using the attached Bento as the exact design, create a 4-frame walk cycle, [facing right], in one single row, evenly spaced. Frames in order: right foot forward, legs passing, left foot forward, legs passing. Only the legs, arms and coat hem move. Same height, same head position, feet on the same line, same face, coat and bell hammer in every frame. Pixel art, large clean square pixels, maximum 16 colors, no anti-aliasing. Solid flat pure green #00FF00 background, no shadow, no text. Landscape format.
```

### 10. Bento atacando e esquivando

```
Using the attached Bento as the exact design, create 5 action poses facing right, in one single row, wide even spacing so the hammer never touches the next pose. Poses in order:
1. hammer pulled back, ready to strike
2. hammer swinging forward at chest height
3. hammer hitting the ground in front of him
4. dodge roll, body curled low
5. hurt, leaning back
Same character size and same foot line in every pose. Pixel art, large clean square pixels, maximum 16 colors, no anti-aliasing, no motion blur, no effects. Solid flat pure green #00FF00 background, no shadow, no text. Landscape format.
```

### 11. Brasa em batalha

Anexe a folha aprovada de Brasa.

```
Using the attached Brasa as the exact design, create 4 full-body battle poses in one single row, evenly spaced, same size, feet on the same line, isometric three-quarter view facing lower left. Poses in order:
1. burning, standing, breathing
2. burning, both arms raised above the head, about to smash the ground
3. burning, leaning forward, charging
4. extinguished, on one knee, cold gray wet rock, no fire, golden bell-shaped core glowing in the chest
Pixel art, large clean square pixels, maximum 24 colors, no anti-aliasing. Solid flat pure green #00FF00 background, no shadow, no smoke outside the body, no text. Landscape format.
```

### 12. Chão da arena

As poças e os pilares ficam separados, porque precisam aparecer, sumir e cobrir Bento durante a luta.

```
Create only the floor of a circular battle arena, isometric camera at a fixed 45 degree angle, so the circle appears as an ellipse exactly twice as wide as it is tall. Cracked dark volcanic stone in violet-gray, faint ember lines in the cracks, a thin carved ring in the middle. Completely flat: no walls, no pillars, no water, no characters, no objects. Pixel art, large clean square pixels, no anti-aliasing. The area outside the ellipse is solid flat pure green #00FF00. Landscape format.
```

### 13. Objetos separados

Uma imagem para a arena e outra para a vila.

```
Create 5 separate game objects in one row, evenly spaced, not touching, isometric three-quarter view, light from the upper left:
1. round shallow pool of clear blue water with a stone rim, as an ellipse twice as wide as tall
2. the same pool, dry and empty
3. tall cracked ancient stone pillar with worn bell carvings
4. broken low stump of the same pillar
5. small ball of fire
Match the violet-gray stone of the attached arena. Pixel art, large clean square pixels, maximum 16 colors, no anti-aliasing. Solid flat pure green #00FF00 background, no shadow, no text. Landscape format.
```

```
Create 8 separate game objects in 2 rows of 4, evenly spaced, not touching, high top-down three-quarter view, front side visible, light from the upper left:
1. small stone house with slate roof
2. dark pine tree
3. closed stone gate with a bell carving
4. low stone wall segment
5. campfire with three logs, lit
6. the same campfire, burned out, gray ash
7. bell-shaped standing stone, dull gray
8. the same standing stone, glowing gold
Match the attached village scene. Pixel art, large clean square pixels, maximum 16 colors, no anti-aliasing. Solid flat magenta #FF00FF background, no shadow, no text. Landscape format.
```

## Segunda leva: interface, itens, casas e poder

Os prompts 14 e 16 a 21 já foram gerados e estão no jogo. Faltam o 15 (molduras) e os 22 e 23 (Bento de armadura andando e atacando) e os 24 a 28 (abertura, Clara, fagulhas, objetos da mata e da masmorra e moradores).

### 14. Ícones dos botões e da vida

```
Create 8 separate game interface icons in 2 rows of 4, evenly spaced, not touching, all the same size, each one a simple bold symbol readable at 24 pixels:
1. golden bell-headed hammer in a diagonal swing
2. leather boot with two short speed lines
3. small golden hand bell
4. large golden bell bursting with light rays
5. round glass bottle with red potion and cork
6. brown leather backpack
7. full red heart
8. the same heart, empty, dark gray
Pixel art, large clean square pixels, dark outline, maximum 16 colors, no anti-aliasing. No circle, no frame and no button behind the icons. Solid flat pure green #00FF00 background, no shadow, no text. Landscape format.
```

### 15. Molduras da interface

```
Create 4 separate game interface pieces, evenly spaced, not touching, carved from the same mauve-gray stone as the attached arena pillars, with thin bell-gold details:
1. round button frame, empty dark center
2. the same round frame, glowing gold and orange, for a power that is ready
3. long horizontal health bar frame, empty dark center, a small flame ornament at the left end
4. rectangular dialog panel frame, wide, empty dark center, small bell ornaments in the corners
Pixel art, large clean square pixels, maximum 16 colors, no anti-aliasing. Flat front view. Solid flat pure green #00FF00 background, no shadow, no text. Landscape format.
```

### 16. Armaduras e itens

```
Create 6 separate game item icons in 2 rows of 3, evenly spaced, not touching, all the same size, three-quarter front view, readable at 32 pixels:
1. thick blacksmith gloves, scorched brown leather with small brass plates
2. reinforced muted blue wool coat with leather plates and mauve trim
3. light worn leather boots with a small feather tied to the side
4. old mauve bell ringer hood with a small golden bell pin
5. a red ribbon tied in a loose bow
6. a silver bell-shaped amulet on a cord
Pixel art, large clean square pixels, dark outline, maximum 24 colors, no anti-aliasing. Solid flat pure green #00FF00 background, no shadow, no text. Landscape format.
```

### 17. Interior das casas, vazio

Anexe a vila aprovada.

```
Create the empty interior of a small stone cottage from the attached village, for a top-down game. High top-down three-quarter camera, straight horizontal and vertical layout, no perspective lines. One rectangular room: a back wall of mauve-gray stone at the top with two small windows glowing with warm light, dark wooden plank floor, thin dark side walls, and one open doorway in the center of the bottom wall. Completely empty floor: no furniture, no rug, no objects, no people. The room is slightly wider than tall and fills most of the image. Outside the room is solid flat black. Pixel art, large clean square pixels, maximum 24 colors, no anti-aliasing, no text. Square format.
```

### 18. Móveis das casas

Use fundo magenta. Anexe o interior aprovado.

```
Create 10 separate furniture objects in 2 rows of 5, evenly spaced, not touching, high top-down three-quarter view with the front side visible, same pixel size, matching the attached room:
1. closed wooden chest with brass fittings
2. the same chest, open and empty
3. clay pot
4. the same clay pot, broken into pieces
5. simple wooden bed with a muted blue blanket, headboard at the top
6. wooden table with a candle and an open book
7. bookshelf with books and jars
8. blacksmith anvil on a wood stump
9. sewing table with cloth and thread
10. worn dark red rug, flat on the floor
Pixel art, large clean square pixels, dark outline, maximum 32 colors, no anti-aliasing. Solid flat magenta #FF00FF background, no shadow, no text. Landscape format.
```

### 19. Grande Badalada, o poder

```
Create 4 frames of a special attack effect in one single row, evenly spaced, not touching:
1. a giant translucent golden bell with ancient carvings, seen from the front, glowing
2. the same bell tilted to the left, ringing, with short light rays
3. the same bell tilted to the right, ringing, with short light rays
4. the bell breaking into golden light shards
Same bell size in frames 1 to 3. Bell gold #F2C14E as the main color. Pixel art, large clean square pixels, maximum 16 colors, no anti-aliasing, no blur. Solid flat pure green #00FF00 background, no text. Landscape format.
```

### 20. Bento com a armadura completa

Anexe a folha das cinco direções (prompt 8). Se ficar bom, repetimos com a mesma roupa os prompts 9 e 10.

```
Using the attached Bento sprite sheet as the exact design, create the same 5 poses in the same order, same size and same foot line, now wearing his full armor: mauve hood lowered on the shoulders with a small golden bell pin, leather plates over the chest and shoulders of the same blue coat, thick brown gloves with brass plates, light boots with a small feather. Same face, hair and bell hammer in every pose. Pixel art, large clean square pixels, maximum 24 colors, no anti-aliasing. Solid flat pure green #00FF00 background, no shadow, no lines between poses, no text. Landscape format.
```

### 21. Brasa de costas

Anexe a folha de batalha de Brasa (prompt 11).

```
Using the attached Brasa as the exact design, create the same 4 battle poses in the same order, same size and same foot line, now seen from behind, isometric three-quarter back view facing upper left: rocky back and shoulders on fire, face and chest not visible. In pose 4 the fire is out, cold gray wet rock. Pixel art, large clean square pixels, maximum 24 colors, no anti-aliasing. Solid flat pure green #00FF00 background, no shadow, no smoke outside the body, no text. Landscape format.
```

### 22. Bento de armadura andando

Anexe a folha da armadura (prompt 20). Gere uma direção por vez, trocando o trecho entre colchetes por `facing right`, `facing the viewer`, `facing away, back visible` e `facing away in three-quarter view toward the upper right`.

```
Using the attached armored Bento as the exact design, create a 4-frame walk cycle, [facing right], in one single row, evenly spaced. Frames in order: right foot forward, legs passing, left foot forward, legs passing. Only the legs, arms and coat hem move. Same height, same head position, feet on the same line, same face, mauve hood, leather shoulder plates, brown gloves, feather boots and bell hammer in every frame. Pixel art, large clean square pixels, maximum 24 colors, no anti-aliasing. Solid flat pure green #00FF00 background, no shadow, no text. Landscape format.
```

### 23. Bento de armadura atacando

Anexe a folha da armadura (prompt 20).

```
Using the attached armored Bento as the exact design, create 5 action poses facing right, in one single row, wide even spacing so the hammer never touches the next pose. Poses in order:
1. hammer pulled back, ready to strike
2. hammer swinging forward at chest height
3. hammer hitting the ground in front of him
4. dodge roll, body curled low
5. hurt, leaning back
Same mauve hood, leather shoulder plates, brown gloves and feather boots, same character size and same foot line in every pose. Pixel art, large clean square pixels, maximum 24 colors, no anti-aliasing, no motion blur, no effects. Solid flat pure green #00FF00 background, no shadow, no text. Landscape format.
```

### 24. Cenas da abertura

Hoje a abertura usa montagens com os sprites do jogo. Estas artes substituem uma por uma. Anexe o Bento aprovado e gere uma cena por vez, trocando o trecho entre colchetes.

```
Create a cinematic pixel art story scene for the opening of a classic 16-bit fantasy RPG: [SCENE]. Dark, melancholic and epic mood, strong silhouettes, limited palette of mauve, deep blue and bell gold, maximum 32 colors, large clean square pixels, no anti-aliasing. Keep the main subject in the center. No text, no letters, no frame. Wide landscape format, 16:9.
```

Cenas para o lugar de `[SCENE]`:

1. `five colossal giants standing on the horizon at night, each with a different glow: orange fire, forest green, stone gray, brass gold and violet`
2. `a small stone village on a mountain at night, a young bell ringer next to a huge ancient bell, warm windows, moon`
3. `at sunset, a laughing young girl with a red ribbon in her brown hair runs ahead, her older brother in a blue coat follows, a mountain field`
4. `inside a small stone cottage at dawn, a young man in a blue coat stands looking at an empty, neatly made bed, a second bed beside it`
5. `a young man in silhouette facing a giant glowing golden bell in total darkness, light coming from inside the bell`
6. `a tiny young man with a bell hammer walking toward a colossal dark stone giant with two glowing eyes and fire behind it`

### 25. Clara

Anexe a folha das cinco direções do Bento (prompt 8).

```
Using the attached Bento sheet only as style, scale and pixel size reference, create Clara, his younger sister, about 10 years old: long brown wavy hair tied with a red ribbon, light mauve dress, small brown boots, a tiny silver bell on her wrist, curious smile. 5 poses in one single row, evenly spaced, feet on the same line: facing the viewer, three-quarter front, side facing right, running to the right, facing away. She is 75% of Bento's height. Pixel art, large clean square pixels, maximum 24 colors, no anti-aliasing. Solid flat pure green #00FF00 background, no shadow, no text. Landscape format.
```

### 26. Fagulhas e chama guardiã

```
Create fire spirit enemies for a top-down pixel art RPG, in one single row, evenly spaced, not touching: 
1 to 3. a small round living ember with two dark eyes, 3 frames of flickering flame
4. the same small ember, angry, leaning forward to attack
5 and 6. a large guardian flame three times bigger, with a cracked dark stone core and two dark eyes, 2 frames of flickering flame
7. the large guardian soaked, gray smoke, fire almost out
Pixel art, large clean square pixels, dark outline, maximum 24 colors, no anti-aliasing. Solid flat pure green #00FF00 background, no shadow, no text. Landscape format.
```

### 27. Objetos da mata e da masmorra

Use fundo magenta. Anexe a vila aprovada.

```
Create 10 separate objects in 2 rows of 5, evenly spaced, not touching, high top-down three-quarter view with the front side visible, same pixel size, matching the attached village:
1. cave dungeon entrance: a carved stone arch with a bell symbol built into a dark rocky hill, black opening
2. ancient standing stone with worn carvings, softly glowing blue
3. thick dead tree without leaves
4. fallen mossy log
5. bush with small mauve flowers
6. wooden signpost with a blank board
7. stone wall torch, lit
8. broken stone statue of a bell ringer
9. pile of old bones and burned wood
10. closed iron gate between two short stone pillars
Pixel art, large clean square pixels, dark outline, maximum 40 colors, no anti-aliasing. Solid flat magenta #FF00FF background, no shadow, no text. Landscape format.
```

### 28. Moradores da vila

Hoje os moradores são o Bento com outras cores. Anexe a folha do Bento (prompt 8).

```
Using the attached Bento sheet only as style, scale and pixel size reference, create 5 different villagers of a cold mountain village, in one single row, evenly spaced, full body, facing the viewer, feet on the same line, not touching:
1. Tomé, a broad strong blacksmith about 45 years old, short black beard, leather apron, rolled-up sleeves, strong hands
2. Rosa, a seamstress about 35 years old, red hair in a bun, wine-colored dress, blue thread and a needle in her hand
3. Nico, a restless blond boy about 9 years old, green patched vest, short pants, big smile, 70% of the height of the adults
4. Jacinta, a street vendor about 50 years old, dark hair under a yellow headscarf, colorful shawl, big shoulder bag
5. a wooden market stall with a red and cream striped awning, potions and pots on the counter
Each person must have a clearly different body shape and silhouette. Pixel art, large clean square pixels, dark outline, maximum 40 colors, no anti-aliasing. Solid flat magenta #FF00FF background, no shadow, no text. Landscape format.
```

### 29. Capela da vila

Substitui o desenho provisório da capela. Anexe a cena da vila (prompt 5) e a folha de objetos (prompt 13b).

```
Using the attached images only as style, scale and pixel size reference, create one small old stone village chapel for a cold mountain village, seen from the front with the same camera angle as the attached house: terracotta tiled roof, a tall narrow stone facade with a simple golden cross on top, an EMPTY arched opening where the bell should hang, a small stained glass window in blue and red, a wooden door with two stone steps on the right side. Humble, silent, well cared for. Pixel art, large clean square pixels, dark outline, maximum 40 colors, no anti-aliasing. Solid flat magenta #FF00FF background, no shadow, no text. Square format.
```

### 30. Altar, medalha e terço

```
Using the attached image only as style and pixel size reference, create 6 separate objects in two rows of three, evenly spaced, not touching:
1. a small stone altar with a white cloth, a simple wooden cross and two lit candles
2. exactly the same altar with the two candles burned out and no flame
3. a simple wooden church bench seen from behind
4. a round golden Saint Benedict medal with a plain cross in the center and a small ring on top
5. a rosary with dark red beads and a golden cross
6. a short broken piece of the same rosary, with ten beads
Pixel art, large clean square pixels, dark outline, maximum 40 colors, no anti-aliasing. Solid flat magenta #FF00FF background, no shadow, no letters, no text. Landscape format.
```

### 31. Fubá, o cão

Substitui o desenho provisório. Anexe a captura do jogo com o cão e a folha do Bento (para o tamanho do pixel).

```
Using the attached images only as style, scale and pixel size reference, create a sprite sheet of ONE small Brazilian caramel mutt dog: short golden-brown fur, cream muzzle, belly and tail tip, darker floppy ears, thin but friendly, red collar with one small golden bell. The same dog in every pose, always seen from the side and facing right. Two rows of four, evenly spaced, not touching:
row 1: standing; walking step 1; walking step 2; walking step 3
row 2: sitting and looking up; barking with front legs low; sleeping curled up; sniffing the ground
Pixel art, large clean square pixels, dark outline, maximum 24 colors, no anti-aliasing. Solid flat magenta #FF00FF background, no shadow, no text. Landscape format.
```

## Aprovar e corrigir

Aprove uma imagem quando Bento ou Brasa forem reconhecíveis com ela reduzida ao tamanho em que aparece no celular.

| Problema | O que pedir |
| --- | --- |
| O rosto ou a roupa mudou | Use the attached approved image as the exact design. Change only the pose. |
| Pixels borrados | Hard-edged square pixels on one consistent grid, no anti-aliasing, no gradients. |
| Brasa parece um demônio | Make it look ancient, tired and sad. No horns, no fangs, no angry expression. |
| Cenário com horizonte | Fixed isometric camera looking down, no horizon, no sky, no vanishing point. |
| Detalhe demais | Fewer details, larger shapes, maximum 16 colors, readable at 64 pixels tall. |

O pixel art do ChatGPT costuma sair fora da grade e com tamanhos desiguais. Por isso, toda peça passa por um tratamento antes de entrar no jogo: recorte do fundo, ajuste à grade de pixels, redução de cores e alinhamento dos pés.
