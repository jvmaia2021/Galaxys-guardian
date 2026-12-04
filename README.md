# Galaxy's Guardian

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

- Você começa com 5 vidas, 10 lasers e 1 escudo.
- A cada 50 pontos você sobe de fase. Na fase 10 os asteroides param e a Nave-Mãe aparece.
- Asteroides que passam por você dão pontos; destruí-los dá mais.
- **Naves azuis** atravessam a tela pela lateral e perseguem você.
- **Naves roxas (Sentinelas)** descem devagar e roubam seus lasers se encostarem. Só o laser de plasma as destrói.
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
Galaxys-guardian/
├── galaxys_guardian/
│   └── main.py        # o jogo inteiro
├── requirements.txt   # dependências (pygame)
└── README.md
```

## Próximos passos

- Corrigir bugs conhecidos
- Separar o código em módulos
- Tela de pausa, recorde salvo e sons
- Sprites no lugar das formas geométricas (apesar de gostar da estética geométrica)

## Autor

João Victor Pessoa Maia — [LinkedIn](https://www.linkedin.com/in/joao-vmaia)
