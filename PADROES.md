# Padrões do código

Regras que o código do Galaxy's Guardian segue. Valem para todo código novo.

## Nomes

1. Tudo em português, sem acento e sem ç (fase, nave_mae, municao). Ficam em inglês só os nomes que vêm do Python e do Pygame (Rect, blit, tick).
2. Nada de abreviação: asteroides e não ast, mensagem e não msg. Letras soltas só para x, y, dx, dy, i e _ (quando o valor não é usado).
3. Listas no plural e sem "lista_": asteroides, lasers, itens. No for, o singular do mesmo nome: for laser in dados["lasers"].
4. Funções começam com verbo no infinitivo: criar_, atualizar_, desenhar_, reiniciar_. Funções de desenho recebem tela como primeiro parâmetro.
5. Maiúsculas só para o que não muda: constantes (LARGURA, VERSAO, DICAS, cores), predefinições (PREDEFINICAO_JOGO, PREDEFINICAO_NAVE_MAE) e textos usados como etiqueta ("VIDA", "CIMA", "PENALIZADO"). Variáveis e chaves do dicionário dados ficam em minúsculas, separadas por _.

## Nomes escolhidos

- Chefe final: nave_mae (na tela, Nave-Mãe).
- Naves roxas: sentinela.
- Naves azuis: patrulheiro (teste para a próxima atualização).
- Estados do jogo em português: INICIO, JOGANDO, VITORIA_ESPERA, DERROTA_ESPERA, VITORIA, DERROTA.
- Contadores de tempo usam "tempo" em vez de "timer" (tempo_zona, mensagem_tempo, TEMPO_ITEM). O tempo entre quadros se chama delta_tempo.
- Estado da nave do jogador: estado_jogador, separado de estado_jogo.

## Imports

Cada arquivo importa só o que usa, sem "import *". A ordem é sempre a mesma, em três blocos separados por uma linha em branco:

1. Bibliotecas do Python (math, random, sys, time).
2. Bibliotecas instaladas (pygame).
3. Arquivos do jogo, nesta ordem: config, efeitos, itens, jogador, inimigos, combate, estado, telas.

## Configurações

Os valores que podem ser ajustados ficam no config.py, em dicionários de predefinições com nome em maiúsculas, começando por PREDEFINICAO_ (por exemplo, PREDEFINICAO_JOGADOR). Os valores que sempre começam iguais, como contadores em zero, ficam direto onde são criados.

## Documentação e comentários

1. Todo arquivo começa com uma docstring de uma linha dizendo o que ele reúne.
2. Toda função tem uma docstring logo abaixo do def, em uma frase, dizendo o que ela faz. Se a função devolve algo, a docstring diz o quê. Depois da docstring vem uma linha em branco.
3. O código de cada arquivo é dividido em seções no formato `# --- Título ---`, só com a primeira letra maiúscula.
4. Não há comentários soltos no meio do código: os nomes e as docstrings devem bastar. Quando o motivo de um trecho não for óbvio, ele ganha um comentário curto na linha de cima, explicando o porquê.
5. Comentários e docstrings não citam números de linha, versões antigas ou instruções de tutorial, e precisam ser atualizados junto com o código que descrevem.

## Outras regras

1. Funções que alteram o dados recebem o dados como primeiro parâmetro. Nas funções de desenho, ele vem logo depois de tela, que também tem prioridade sobre outros parâmetros.
2. O loop segue a ordem eventos, atualização e desenho. As funções fazem o trabalho e, quando precisam avisar algo, devolvem True ou False. Só o main.py troca o estado_jogo.
3. As dicas devem ser organizadas de acordo com suas categorias, iniciadas com letras maiúsculas e finalizadas em pontuação. As dicas sobre a jogabilidade começam com "DICA:". Os comentários sobre o desenvolvimento e as referências a atualizações futuras são revistos a cada atualização.
