# Plano da demo: janeiro de 2027

Pedido do Guilherme em 02/01/2027: ter uma demo publicada na Steam, no Android e no iPhone até o fim de janeiro.

A demo é o **capítulo 1**, da abertura até a vitória sobre Brasa e a escolha, com fecho de "continua". Nada novo entra antes dela: ideias vão para a lista.

## O que dá para ter em 31/01

| Lugar | Meta realista em 31/01 | O que manda no prazo |
| --- | --- | --- |
| Steam | Página "Em breve" no ar, com lista de desejos. Demo enviada para análise; no ar em fevereiro | Página: 3 a 5 dias úteis. Versão: em novembro de 2026 a Valve avisou até 12 dias úteis. Há 30 dias de espera entre pagar a taxa e lançar; a documentação não diz se vale para a demo, conferir no painel |
| Android (conta pessoal, no CPF, decidido em 02/01) | Teste fechado rodando. Aberto a todos, só se tudo der certo | Conta pessoal nova: 12 testadores por 14 dias seguidos, depois cerca de 7 dias de análise. |
| iPhone | Teste por link público no TestFlight | A Apple não aceita demo na App Store, só no TestFlight. Para a loja, precisa ser apresentado como jogo completo |

O festival de demos da Steam de fevereiro foi cancelado. O próximo é de 14 a 21 de junho de 2027, com inscrição até 25 de abril: bom momento para a demo brilhar.

## Semana a semana

| Semana | Guilherme | Claude |
| --- | --- | --- |
| 1: 02 a 10/01 | Nome definitivo. Contas da Steam, do Google e da Apple. Jogar no celular com som. Artes 15, 22, 23, 29, 30 e 31. Lista de 15 testadores com Android | Jogo sem internet, fecho da demo e primeiros aplicativos. Pausa e som já ficam na mochila |
| 2: 11 a 17/01 | Cinco pessoas jogam sem ajuda. Aprovar textos e imagens da página | Página da Steam em português e inglês, vídeo curto, política de privacidade, envio do teste do Android e do iPhone |
| 3: 18 a 24/01 | Cobrar os testadores: todos os dias, sem ninguém sair | Corrigir o que os testes mostrarem, jogo em inglês, envio da versão da Steam |
| 4: 25 a 31/01 | Pedir a liberação no Google. Começar a divulgação | Correções pedidas pelas lojas |

## Como vira aplicativo

Para a demo, o jogo do navegador é embalado como está: Capacitor no Android e no iPhone, Electron no computador. Trocar de motor agora estouraria o prazo; a decisão volta depois da demo. As versões são montadas pelo GitHub Actions, que tem máquina da Apple, então não é preciso ter um Mac. Tudo fica em `app/`; a receita está em `.github/workflows/o-sineiro-apps.yml`. O código `com.osineiro.jogo` identifica o aplicativo e não muda depois do primeiro envio às lojas: confirmar o nome antes.

## Limites da demo

- Sem anúncios, sem loja com dinheiro real e sem coleta de dados. Isso encurta as análises.
- A Steam pede declaração do uso de IA na arte.
- Nas contas, senha, documento e cartão são só com o Guilherme.

## Falta conferir

- Custos: Steam US$ 100 por jogo; Google US$ 25 uma vez e Apple US$ 99 por ano (estes dois de memória).
- Conta pessoal mostra o nome da pessoa nas lojas: no iPhone, como vendedor; no Android, no perfil do desenvolvedor, e com ganhos pode aparecer também o endereço (de memória).
- Passar o jogo para uma empresa depois é possível, mas dá trabalho.
