![O Cujo](docs/capa.jpg)

# O Cujo

Jogo de cartas de traição para 3 a 6 jogadores.

O mundo está acabando, e vocês se juntam para despertar uma divindade antiga, a única que pode salvar tudo. O Cujo não vai deixar.

**[Jogar agora](https://COLOQUE-SEU-LINK-AQUI)** no navegador, contra bots ou online com os amigos.

![A mesa do jogo](docs/mesa.jpg)

## Como se vence

- **Pacto de Sangue:** seja o único vivo.
- **Ritual:** o grupo junta 3 selos e alguém já morreu. Uma rodada depois do 3º selo, vence quem estiver vivo e com a **intenção secreta** cumprida.

Se ninguém conseguir, o Cujo vence. Dá para mudar de ideia no meio do jogo.

## Uma rodada

1. **Objetivo:** abre um novo. Se o grupo cumprir, ganha um selo.
2. **Turnos:** cada um faz 1 ação: atacar, pegar 2 moedas, pegar 1 carta ou usar um personagem.
3. **O Cujo ataca:** um dado escolhe quem, outro escolhe o que acontece.
4. **Selo:** hora de ver se o grupo cumpriu o objetivo.

![Personagens do jogo base](docs/personagens.jpg)

A cada 3 rodadas vem a **Noite da Sorte**: todos rolam um dado, até o Cujo, e o maior ganha um prêmio.

## Expansões

São três, todas opcionais, e dá para juntar até duas por partida.

### A morte não é nada

![A morte não é nada](docs/expansao-1.jpg)

Quem morre continua na mesa como **fantasma**. A cada rodada, ele visita um vivo e rola o dado: par protege, ímpar rouba uma carta. Com 3 cartas roubadas, pode voltar à vida.

### Espinhos e Rosas

![Espinhos e Rosas](docs/expansao-2.jpg)

Encontros, noivados e ciúme. No **Encontro**, os dois escolhem em segredo entre rosa e espinho: dá para confiar ou trair.

### Caçadores e Feras

![Caçadores e Feras](docs/expansao-3.jpg)

Outro jeito de jogar, bem mais sangrento, com 6 vidas e só 2 selos para o Ritual:

- **Mãos abertas:** todos veem as cartas de todos. Só a intenção é secreta.
- **Dois lados:** Caçadores ganham moedas ao causar dano, e Feras ganham vida.
- **Combinar:** duas cartas iguais viram uma mais forte.
- **Besta:** com 2 vidas ou menos, você bate mais forte.
- **Frenesi:** matou alguém, joga de novo.

A Noite da Sorte vira **Noite da Caça**: o maior dado ganha um prêmio, e o menor perde 1 vida.

![Noite da Sorte e Noite da Caça](docs/noites.jpg)

### Uma arena para cada mistura

![As seis arenas das expansões](docs/arenas.jpg)

## Online

Uma pessoa cria a sala e manda o código. Quem criou escolhe as expansões e quantas vitórias valem a série, de 1 a 10, e pode trocar as expansões entre uma partida e outra. Lugar vazio vira bot.

## Para mexer no código

HTML, CSS e JavaScript, sem framework. O online usa WebRTC, com PeerJS.

| Caminho | O que tem |
|---|---|
| `site/` | O jogo pronto. É esta pasta que vai para o ar |
| `src/engine.js` | Regras e bots |
| `src/net.js` | Partidas online |
| `src/page.html` | Telas, estilo, sons e treino |
| `montar.py` | Junta `src/` em `site/index.html` |
| `testes/` | Conferem as regras e simulam partidas entre bots |
| `docs/` | Imagens deste README |

Edite os arquivos em `src/`, nunca o `site/index.html` direto. Depois:

```sh
python3 montar.py

# confere as regras
node testes/regras-morte.js
node testes/regras-cacadores.js
node testes/regras-misturas.js

# bots jogam 300 partidas
node testes/simular.js 300
```
