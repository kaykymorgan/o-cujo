# O Cujo

Jogo de cartas de traição para 3 a 6 jogadores. Cooperem para completar o ritual, ou traiam todo mundo.

Joga no navegador, contra bots ou online com código de sala.

## Como se vence

- **Pacto de Sangue:** seja o único vivo.
- **Ritual:** o grupo junta 3 selos e alguém já morreu. Uma rodada depois do 3º selo, vence quem estiver vivo e com a intenção secreta cumprida.

Se ninguém conseguir, o Cujo vence.

## Pastas

| Caminho | O que tem |
|---|---|
| `site/` | O jogo pronto. É esta pasta que vai para o ar |
| `src/engine.js` | Regras do jogo e bots |
| `src/net.js` | Partidas online (PeerJS) |
| `src/page.html` | Telas, estilo e treino |
| `montar.py` | Junta `src/` em `site/index.html` |
| `testes/simular.js` | Bots jogam partidas sozinhos para conferir o equilíbrio |

## Mudando o jogo

Edite os arquivos em `src/`, nunca o `site/index.html` direto. Depois:

```
python3 montar.py
node testes/simular.js 300
```

## Tecnologia

HTML, CSS e JavaScript, sem framework. O online usa WebRTC com PeerJS.
