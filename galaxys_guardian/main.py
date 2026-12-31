"""Inicializa o jogo e executa seu loop principal."""

import time
import sys

import pygame

from config import LARGURA, ALTURA, TITULO
from config import BRANCO
from config import PREDEFINICAO_ESTRELAS
from config import PREDEFINICAO_PARTICULA_FOGO_DERROTA, PREDEFINICAO_PARTICULA_FOGO_VITORIA
from config import PREDEFINICAO_PARTICULA_ESTOURO_DERROTA, PREDEFINICAO_PARTICULA_ESTOURO_VITORIA
from config import PREDEFINICAO_JOGO, PREDEFINICAO_JOGADOR
from efeitos import desenhar_triangulo, desenhar_particulas
from efeitos import criar_particulas, criar_estrelas
from efeitos import preparar_explosao_final
from itens import criar_item, atualizar_itens, desenhar_itens
from jogador import mover_jogador, atirar, atualizar_zona, desenhar_jogador
from inimigos import sortear_sentinela
from inimigos import atualizar_nave_mae, atualizar_asteroides, atualizar_sentinela, atualizar_patrulheiro
from inimigos import desenhar_inimigos, desenhar_nave_mae
from inimigos import disparar_ataque_nave_mae
from combate import atualizar_lasers, desenhar_lasers
from estado import reiniciar_jogo, subir_fase
from telas import mostrar_carregamento, desenhar_fundo
from telas import desenhar_painel, desenhar_avisos, desenhar_vitoria, desenhar_derrota, desenhar_inicio

# --- Configurações de display ---
pygame.init()
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption(f"{TITULO}")

# --- Define o estado inicial ---
dados = reiniciar_jogo()
estrelas = criar_estrelas(PREDEFINICAO_ESTRELAS)
relogio = pygame.time.Clock()
estado_jogo = 'INICIO'

TEMPO_ITEM = pygame.USEREVENT + 1
pygame.time.set_timer(TEMPO_ITEM, 10000)
TEMPO_ATAQUE_NAVE_MAE = pygame.USEREVENT + 2

# --- Loop principal ---
while True:
    agora = time.time()
    delta_tempo = relogio.get_time() / 1000

    # --- Evento ---
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if estado_jogo == 'JOGANDO':
            if evento.type == TEMPO_ITEM:
                novo_item = criar_item(dados, emergencia_vida=(dados["vidas"] <= PREDEFINICAO_JOGO["vidas_emergencia"]))
                dados["itens"].append(novo_item)

            if evento.type == TEMPO_ATAQUE_NAVE_MAE and dados["nave_mae"]["ativo"]:
                disparar_ataque_nave_mae(dados)

            if evento.type == pygame.KEYDOWN:
                atirar(dados, evento)

        elif evento.type == pygame.KEYDOWN:
            if estado_jogo == 'INICIO' and evento.key == pygame.K_SPACE:
                mostrar_carregamento(tela, estrelas)
                dados = reiniciar_jogo()
                estado_jogo = 'JOGANDO'

            elif estado_jogo in ['DERROTA', 'VITORIA']:
                estado_jogo = 'INICIO'

    # --- Atualização ---
    if estado_jogo in ['JOGANDO', 'VITORIA_ESPERA', 'DERROTA_ESPERA']:
        retangulo_jogador = pygame.Rect(
            dados["nave_x"] - PREDEFINICAO_JOGADOR["centro_jogador_colisao"],
            dados["nave_y"] - PREDEFINICAO_JOGADOR["centro_jogador_colisao"],
            PREDEFINICAO_JOGADOR["largura_jogador_colisao"],
            PREDEFINICAO_JOGADOR["altura_jogador_colisao"])
        mover_jogador(dados, estado_jogo)
        atualizar_asteroides(dados, retangulo_jogador)
        atualizar_patrulheiro(dados, retangulo_jogador)
        atualizar_sentinela(dados, retangulo_jogador)
        atualizar_itens(dados, retangulo_jogador)
        atualizar_zona(dados, delta_tempo)

        if estado_jogo == 'JOGANDO':
            sortear_sentinela(dados)
            atualizar_nave_mae(dados, delta_tempo, retangulo_jogador)

            if subir_fase(dados):
                pygame.time.set_timer(TEMPO_ATAQUE_NAVE_MAE, PREDEFINICAO_JOGO["intervalo_ataque_nave_mae"])

            if atualizar_lasers(dados):
                estado_jogo = 'VITORIA_ESPERA'
                pygame.time.set_timer(TEMPO_ATAQUE_NAVE_MAE, 0)
                preparar_explosao_final(
                    dados,
                    PREDEFINICAO_JOGO["fim_tempo_vitoria"],
                    PREDEFINICAO_PARTICULA_ESTOURO_VITORIA,
                    dados["nave_mae"]["x"],
                    dados["nave_mae"]["y"]
                )

            elif dados["vidas"] <= 0:
                estado_jogo = 'DERROTA_ESPERA'
                pygame.time.set_timer(TEMPO_ATAQUE_NAVE_MAE, 0)
                preparar_explosao_final(
                    dados,
                    PREDEFINICAO_JOGO["fim_tempo_derrota"],
                    PREDEFINICAO_PARTICULA_ESTOURO_DERROTA,
                    dados["nave_x"],
                    dados["nave_y"]
                )

        elif estado_jogo in ['VITORIA_ESPERA', 'DERROTA_ESPERA']:
            dados["fim_tempo"] -= delta_tempo

            if dados["fim_tempo"] <= 0:
                estado_jogo = 'VITORIA' if estado_jogo == 'VITORIA_ESPERA' else 'DERROTA'

            if estado_jogo == 'VITORIA_ESPERA':
                criar_particulas(dados, PREDEFINICAO_PARTICULA_FOGO_VITORIA, dados["nave_mae"]["x"],
                                 dados["nave_mae"]["y"])

            if estado_jogo == 'DERROTA_ESPERA':
                criar_particulas(dados, PREDEFINICAO_PARTICULA_FOGO_DERROTA, dados["nave_x"], dados["nave_y"])

    # --- Desenho ---
    desenhar_fundo(tela, estrelas)
    desenhar_particulas(tela, dados)

    if estado_jogo == 'INICIO':
        desenhar_inicio(tela)

    if estado_jogo == 'JOGANDO':
        desenhar_inimigos(tela, dados)
        desenhar_itens(tela, dados)
        desenhar_lasers(tela, dados)
        desenhar_nave_mae(tela, dados, estado_jogo)
        desenhar_jogador(tela, dados, agora)
        desenhar_avisos(tela, dados, delta_tempo)
        desenhar_painel(tela, dados)

    if estado_jogo in ['VITORIA_ESPERA', 'DERROTA_ESPERA']:
        if estado_jogo == 'VITORIA_ESPERA':
            desenhar_nave_mae(tela, dados, estado_jogo)

        elif estado_jogo == 'DERROTA_ESPERA':
            desenhar_triangulo(
                tela,
                BRANCO,
                (dados["nave_x"],
                dados["nave_y"]),
                PREDEFINICAO_JOGADOR["tamanho_jogador"],
                "CIMA"
            )

    if estado_jogo == 'VITORIA':
        desenhar_vitoria(tela, dados)

    elif estado_jogo == 'DERROTA':
        desenhar_derrota(tela, dados)

    pygame.display.flip()
    relogio.tick(60)

