# Galaxy's Guardian 
Versão atual: 26.1.3-beta

Jogo de nave em Python com [Pygame](https://www.pygame.org/). Desvie de asteroides, derrube naves inimigas, junte itens e chegue à fase 10 para enfrentar a Nave-Mãe.

Foi um dos meus primeiros projetos enquanto aprendia a programar, e continua em evolução.

## Como rodar

Você precisa do Python 3 instalado.

```bash
git clone https://github.com/jvmaia2021/Galaxys-guardian.git
cd Galaxys-guardian
pip install -r requirements.txt
python galaxys_guardian/main.py
```

## Controles

| Tecla | Ação |
| --- | --- |
| Setas ou W A S D | Mover a nave |
| Espaço | Atirar (e iniciar o jogo na tela inicial) |
| Qualquer tecla | Continuar nas telas de carregamento e de fim de jogo |

## Como jogar

- Você começa com 5 vidas, 10 lasers e 5 de escudo.
- A cada 50 pontos você sobe de fase. Na fase 10 os asteroides param e a Nave-Mãe aparece.
- Asteroides que passam por você dão pontos; destruí-los dá mais.
- **Naves azuis** atravessam a tela pela lateral e perseguem você.
- **Sentinelas (naves roxas)** descem devagar e roubam seus lasers se encostarem. Só o laser de plasma as destrói.
- **Zona de Conforto:** ficar muito tempo na parte de baixo da tela desativa suas armas e vai tirando seus pontos.
- **Escudo:** absorve um impacto no lugar de uma vida, mas custa 20 pontos.
- **Nave-Mãe:** ao perder metade da vida, solta vários itens.

### Itens

| Cor | Item | Efeito |
| --- | --- | --- |
| Verde | Vida | +1 vida (até 5) |
| Amarelo | Pontos | +80 pontos |
| Ciano | Laser | +15 lasers |
| Laranja | Escudo | +5 de escudo (até 15) |
| Rosa | Plasma | 10 tiros de plasma, mais fortes |

## Estrutura

```
galaxys_guardian/
├── config.py      # tamanho da tela, cores, versão e predefinições do jogo
├── efeitos.py     # desenho de polígonos, partículas e estrelas
├── itens.py       # itens que caem
├── jogador.py     # nave, tiro e Zona de Conforto
├── inimigos.py    # asteroides, patrulheiros, Sentinelas e Nave-Mãe
├── combate.py     # lasers e colisões
├── telas.py       # fontes, dicas, telas e painel
├── estado.py      # início da partida e subida de fase
└── main.py        # o loop principal
```

## Próximos passos

- Atualizar telas, fontes, nomenclaturas e o visual dos inimigos
- Corrigir bugs conhecidos
- Tela de pausa, recorde salvo e sons
- Sprites no lugar das formas geométricas (apesar de gostar da estética geométrica)

## Versões

O jogo usa versão por ano e número, no formato `AA.N`:

- `26.1` foi a primeira versão de 2026, e `27.1` é a primeira de 2027.
- Uma correção de bugs entre versões vira `26.1.1`, `26.1.2`...
- O sufixo indica o estágio: `-dev` (em construção), `-beta` (jogável, com bugs conhecidos) e sem sufixo (estável).

O histórico completo está no [CHANGELOG](CHANGELOG.md).

Padrões de desenvolvimento do projeto estão em [PADROES](PADROES.md).

## Autor

João Victor Pessoa Maia — [LinkedIn](https://www.linkedin.com/in/joao-vmaia)
