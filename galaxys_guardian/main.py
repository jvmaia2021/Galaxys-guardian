"""Inicializa o jogo e executa seu loop principal."""

import random
import time
import sys

import pygame

from config import LARGURA, ALTURA, TITULO
from config import ROXO, BRANCO
from config import predefinicao_estrelas
from config import particula_fogo_derrota, particula_fogo_vitoria, particula_estouro_derrota, particula_estouro_vitoria
from config import PREDEFINICOES_JOGABILIDADE, PREDEFINICOES_JOGADOR
from efeitos import desenhar_triangulo, desenhar_particulas
from efeitos import criar_particulas, criar_estrelas
from itens import criar_item, atualizar_itens, desenhar_itens
from jogador import mover_jogador, atirar, atualizar_zona, desenhar_jogador
from inimigos import sortear_sentinela
from inimigos import atualizar_nave_mae, atualizar_asteroides, atualizar_sentinela, atualizar_patrulheiro
from inimigos import desenhar_inimigos, desenhar_nave_mae
from inimigos import disparar_ataque_nave_mae
from combate import atualizar_lasers, desenhar_lasers
from estado import reiniciar_jogo
from telas import mostrar_carregamento, desenhar_fundo
from telas import desenhar_painel, desenhar_avisos, desenhar_vitoria, desenhar_derrota,desenhar_inicio

# --- Configurações de display ---
pygame.init()
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption(f"{TITULO}")

# --- Define o estado inicial ---
dados = reiniciar_jogo()

estrelas = criar_estrelas(predefinicao_estrelas)

relogio = pygame.time.Clock()
estado_jogo = 'INICIO'

TEMPO_ITEM = pygame.USEREVENT + 1
pygame.time.set_timer(TEMPO_ITEM, 10000)
TEMPO_ATAQUE_NAVE_MAE = pygame.USEREVENT + 2

# --- Loop principal ---
while True:
    agora = time.time()
    delta_tempo = relogio.get_time() / 1000

    desenhar_fundo(tela, estrelas)
    desenhar_particulas(tela,dados)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if estado_jogo == 'JOGANDO':
            if evento.type == TEMPO_ITEM:
                novo_item = criar_item(dados, emergencia_vida=(dados["vidas"] <= PREDEFINICOES_JOGABILIDADE["vidas_emergencia"]))
                dados["itens"].append(novo_item)

            if evento.type == TEMPO_ATAQUE_NAVE_MAE and dados["nave_mae"]["ativo"]:
                disparar_ataque_nave_mae(dados)

            if evento.type == pygame.KEYDOWN:
                atirar(dados, evento)

        elif evento.type == pygame.KEYDOWN:
            if estado_jogo == 'INICIO' and evento.key == pygame.K_SPACE:
                mostrar_carregamento(tela,estrelas)
                dados = reiniciar_jogo()
                estado_jogo = 'JOGANDO'

            elif estado_jogo in ['DERROTA', 'VITORIA']:
                estado_jogo = 'INICIO'

    if estado_jogo == 'INICIO':
        desenhar_inicio(tela)

    elif estado_jogo == 'JOGANDO':
        desenhar_avisos(tela, dados, delta_tempo)
        desenhar_jogador(tela, dados, agora)
        desenhar_inimigos(tela, dados)
        desenhar_itens(tela, dados)
        desenhar_nave_mae(tela, dados, estado_jogo)
        desenhar_lasers(tela, dados)
        desenhar_painel(tela, dados)

    if estado_jogo in ['JOGANDO', 'VITORIA_ESPERA', 'DERROTA_ESPERA']:
        mover_jogador(dados, estado_jogo)
        atualizar_zona(dados, delta_tempo)
        if dados["fase"] < PREDEFINICOES_JOGABILIDADE["fase_final"] and dados["pontos"] >= dados["fase"] * PREDEFINICOES_JOGABILIDADE["pontos_fase"]:
            dados["fase"] += 1
            if dados["fase"] == PREDEFINICOES_JOGABILIDADE["fase_final"]:
                dados["nave_mae"]["ativo"] = True
                pygame.time.set_timer(TEMPO_ATAQUE_NAVE_MAE, 1000)
                dados["asteroides"].clear()

        retangulo_jogador = pygame.Rect(
            dados["nave_x"] - PREDEFINICOES_JOGADOR["centro_jogador_colisao"],
            dados["nave_y"] - PREDEFINICOES_JOGADOR["centro_jogador_colisao"],
            PREDEFINICOES_JOGADOR["largura_jogador_colisao"],
            PREDEFINICOES_JOGADOR["altura_jogador_colisao"])
        atualizar_asteroides(dados, retangulo_jogador)
        atualizar_patrulheiro(dados, retangulo_jogador)
        atualizar_sentinela(dados, retangulo_jogador)

        if estado_jogo == 'JOGANDO':
            sortear_sentinela(dados)

        atualizar_nave_mae(dados, delta_tempo, retangulo_jogador)

        if atualizar_lasers(dados) and estado_jogo == 'JOGANDO':
            estado_jogo = 'VITORIA_ESPERA'
            pygame.time.set_timer(TEMPO_ATAQUE_NAVE_MAE, 0)

            dados["fim_tempo"] = 2.5
            dados["particulas"].clear()
            criar_particulas(particula_estouro_vitoria, dados, dados["nave_mae"]["x"], dados["nave_mae"]["y"])

        atualizar_itens(dados, retangulo_jogador)

        if dados["vidas"] <= 0 and estado_jogo == 'JOGANDO':
            estado_jogo = 'DERROTA_ESPERA'
            pygame.time.set_timer(TEMPO_ATAQUE_NAVE_MAE, 0)

            dados["fim_tempo"] = 2.0
            dados["particulas"].clear()
            criar_particulas(particula_estouro_derrota, dados, dados["nave_x"], dados["nave_y"])

    if estado_jogo in ['VITORIA_ESPERA', 'DERROTA_ESPERA']:
        dados["fim_tempo"] -= delta_tempo
        if estado_jogo == 'DERROTA_ESPERA':
            criar_particulas(particula_fogo_derrota, dados, dados["nave_x"], dados["nave_y"])
            desenhar_triangulo(tela, BRANCO, (dados["nave_x"], dados["nave_y"]), PREDEFINICOES_JOGADOR["tamanho_jogador"], "CIMA")

        elif estado_jogo == 'VITORIA_ESPERA':
            criar_particulas(particula_fogo_vitoria, dados, dados["nave_mae"]["x"], dados["nave_mae"]["y"])
            pygame.draw.rect(tela, ROXO, (dados["nave_mae"]["x"], dados["nave_mae"]["y"], 100, 100))

        if dados["fim_tempo"] <= 0:
            estado_jogo = 'VITORIA' if estado_jogo == 'VITORIA_ESPERA' else 'DERROTA'

    elif estado_jogo == 'VITORIA':
        desenhar_vitoria(tela, dados)

    elif estado_jogo == 'DERROTA':
        desenhar_derrota(tela, dados)

    pygame.display.flip()
    relogio.tick(60)
