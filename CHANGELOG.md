# Histórico de versões

## 26.1-beta (2026-12-06)

### Mudanças
- Código dividido em módulos: config, efeitos, itens, jogador, inimigos, combate, telas e main.
- O bloco de dano, que estava repetido em três lugares, virou uma função só (`levar_dano`).

### Bugs conhecidos
- As Sentinelas aparecem mais quando se mexe o mouse ou se aperta teclas.
- A nave do jogador consegue atravessar a nave mãe.
- Itens que saem da tela nunca são apagados.
- Fundo com naves só aparece no loading


## 25.1-dev (dezembro de 2025)

Primeira versão publicada, com todo o código em um único arquivo (`main.py`).
Numerada depois, quando o padrão de versões foi criado.

- Jogo completo: 10 fases, com a Nave-Mãe na fase 10.
- Asteroides, naves azuis, Sentinelas, itens, escudo, laser de plasma e Zona de Conforto.

