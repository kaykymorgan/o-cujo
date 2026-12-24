# O Cujo

Jogo de cartas de traição para 3 a 6 pessoas, com arte de gravura medieval. Versão web contra bots e online por código de sala.

## Jeito de trabalhar
- Responder em português do Brasil, curto e casual, sem enrolação.
- Mostrar a arte ou a tela em imagem antes de colocar no jogo. Testar antes de adicionar.
- As regras são do Kayky: não mudar número nem regra sem ele pedir.
- Manual impresso e livretos só quando as regras fecharem.

## Pastas
- `site/`: o que vai para o ar (Cloudflare Workers). `index.html` é gerado, `img/` e `mus/` são as imagens e as músicas.
- `src/`: código do jogo. `engine.js` são as regras e os bots, `net.js` é o online, `page.html` é a tela.
- `servidor.js` e `wrangler.jsonc`: a sala online e a publicação.
- `docs/`: as imagens do `README.md`.
- `testes/`: `simular.js` joga partidas só com bots e confere as cartas. Uso: `node testes/simular.js 300`.
- `fontes/`: scripts em Python que geram as artes, as cenas e as músicas. Os caminhos `/home/claude/...` dentro deles são da máquina antiga e precisam ser trocados. `fontes/testes/` já está com os caminhos certos.

## Montar o jogo
Na raiz, `python montar.py` junta `engine.js` e `net.js` no `page.html` e cria `site/index.html`. Ele também troca `'ocujo-` por `'ocujot-` nas chaves salvas no navegador, para não misturar com o que o jogo antigo guardou.

Editar sempre em `src/`, nunca direto no `site/index.html`. Para testar: `npx wrangler dev` e abrir `http://localhost:8787/`.

## Regras
- 7 vidas. 63 personagens (17 tipos), 42 especiais (21 tipos, 2 de cada), 14 objetivos, 16 intenções.
- Quantidade por personagem: Vampiro 3, Bicho-papão 3, Zumbi 3, Carniceiro 3, Dragão 2, Humano 5, Múmia 5, Quimera 4, Sacerdote 5, Duende 4, Poltergeist 4, Bruxa 5, Basilisco 4, Cupido 3, Metamorfo 3, Mago 3, Coveiro 4.
- Rodada: abre objetivo e todos ganham 1 moeda; fantasmas; turnos; o Cujo ataca; objetivo cumprido dá 1 selo.
- Turno: 1 ação (atacar, 2 moedas ou personagem). De graça: 1 carta, 1 compra, especiais e combinar 2 iguais. Mão de até 8.
- Vitória: Pacto (único vivo) ou Ritual (3 selos, mais uma rodada, com alguém já morto; vence quem está vivo com a intenção cumprida). Ninguém cumpriu: o Cujo vence.
- Fantasma: ímpar protege, par rouba 1 carta. Com 2 cartas ou 4 moedas, volta com 1 vida e 1 carta.
- Cujo: vida = jogadores + 2. Cada ataque nele dá 1 moeda. Ao morrer: 2 de dano = 2 vidas, 3 = 3 vidas, acima de 3 = 3 vidas e 1 moeda por dano extra. O último golpe controla o próximo ataque.
- Intenções com alvo (Vingança, Juramento, Contrato, Rivalidade, Laço Eterno) mostram o nome do jogador no texto.

## Visual aprovado
- Letra Amarante nos títulos e Alegreya nos textos. Floresta vermelha com a lua, papel rasgado, botão principal vermelho.
- Mesa limpa, com respiro: jogadores em retrato redondo com plaquinha escura, textos sem caixa, dourado só no que dá para usar.
- 8 mapas sorteados por partida, sem repetir o último. No online, todos no mesmo.
- Finais na fogueira: aceso com coroa venceu, apagado sobreviveu sem cumprir, azul morreu.
- Avisos do meio da partida (dado, perguntas, fitinhas) ficam no estilo antigo, por decisão do Kayky.
- Trilhas: Valsa no menu, Floresta ou Taverna na mesa conforme o mapa, Catedral a partir do 3º selo. Música abre em 50.

## Falta fazer
1. Testar com gente de verdade: duração, Pacto contra Ritual, cartas esquecidas (bots quase não usam Bruxa e Cupido).
2. Modo Caçada, o segundo modo.
3. Expansões e impressos, depois das regras fechadas.
