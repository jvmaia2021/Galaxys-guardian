# Histórico de versões

## 26.1.2-beta (2026-12-10)

Versão de documentação e organização do código. Nenhuma mudança de jogabilidade.

### Alterado

- Comentários antigos removidos de todos os arquivos.
- Todos os arquivos e funções documentados com docstrings.
- Arquivos divididos em seções no formato `# --- Título ---`.
- Imports do main.py reorganizados na ordem definida no PADROES.md.
- Chamadas longas de texto quebradas em várias linhas e espaçamento padronizado entre blocos.
- PADROES.md atualizado com as regras de documentação e comentários.

### Problemas conhecidos

- A Zona de Conforto permanece ativada mesmo após a pontuação zerar.
- O fundo com naves só aparece na tela de carregamento.
- O estado REATIVANDO nunca acontece, então a mensagem "REATIVANDO SISTEMAS" nunca aparece.
- A Sentinela desce com a ponta virada para cima.
- A nave do jogador atravessa a Nave-Mãe sem levar dano.
- A pontuação final pode mudar durante a explosão de vitória ou derrota, porque itens e asteroides continuam se movendo fora da tela.

## 26.1.1-beta (2026-12-08)

Versão de correções e organização do código. Nenhuma novidade de jogabilidade.

### Corrigido

- As Sentinelas eram sorteadas a cada evento (tecla, mouse, timer) e não a cada quadro. Mexer o mouse fazia aparecer mais Sentinelas.
- A regeneração da Nave-Mãe acontecia quase sempre. A chance de 30% era testada a cada quadro; agora é sorteada uma única vez e só com a Nave-Mãe ainda viva.
- A explosão da Nave-Mãe recomeçava quando um laser que ainda estava no ar acertava durante a animação de vitória.
- O ataque da Nave-Mãe continuava agendado depois da vitória ou da derrota.
- Só o primeiro laser da tela andava a cada quadro.
- As partículas eram movidas em mais de um lugar por quadro, o que deixava as explosões rápidas demais, e eram repintadas de roxo durante a partida.
- A velocidade da barra de carregamento dependia do computador. Agora a tela de carregamento usa o relógio do Pygame, a 60 quadros por segundo.
- O jogo fechava com exit(); agora usa sys.exit().
- A dica do "centro branco" da Nave-Mãe não correspondia ao jogo e foi substituída.

### Alterado

- Nomes de funções, variáveis, chaves do dicionário de dados e estados do jogo padronizados em português, seguindo as regras do PADROES.md. No código, as naves azuis passam a se chamar patrulheiros, as roxas sentinelas e o chefe nave_mae.
- Cada arquivo importa só o que usa, sem "import *".
- config.py com uma constante por linha e a nova constante TITULO.
- O tempo entre quadros é calculado uma vez por quadro.
- Chance de aparecer Sentinela ajustada para o novo sorteio por quadro.
- Barra de carregamento um pouco mais lenta.
- Escudo inicial passou de 1 para 5.
- "SCORE FINAL" virou "PONTUAÇÃO FINAL" nas telas de vitória e derrota.
- Dicas novas, e duas dicas que não valiam mais foram removidas.
- O arquivo PADROES.md foi adicionado ao projeto, com regras de desenvolvimento do jogo.

### Problemas conhecidos

- A Zona de Conforto permanece ativada mesmo após a pontuação zerar.
- O fundo com naves só aparece na tela de carregamento.
- O estado REATIVANDO nunca acontece, então a mensagem "REATIVANDO SISTEMAS" nunca aparece.
- A Sentinela desce com a ponta virada para cima.
- Os comentários do código ainda não seguem um padrão e alguns citam nomes antigos. Eles serão refeitos na 26.1.2.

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
