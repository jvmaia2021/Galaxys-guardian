"""Cria o estado inicial de uma partida"""

import pygame

from config import PREDEFINICOES_JOGO, PREDEFINICOES_JOGADOR
from config import PREDEFINICAO_NAVE_MAE
from inimigos import criar_asteroide


# --- Padrão de início ---

def reiniciar_jogo():
    """Cria e retorna o estado inicial de uma nova partida."""

    dados = {
        "nave_x": PREDEFINICOES_JOGADOR["x_jogador"],
        "nave_y": PREDEFINICOES_JOGADOR["y_jogador"],
        "vidas": PREDEFINICOES_JOGADOR["vidas_jogador_inicial"],
        "maximo_vidas": PREDEFINICOES_JOGADOR["vidas_jogador_maximo"],
        "pontos": PREDEFINICOES_JOGO["pontos"],
        "fase": PREDEFINICOES_JOGO["fase"],
        "tiros": PREDEFINICOES_JOGADOR["tiros"],
        "plasma_tiros": PREDEFINICOES_JOGADOR["plasma_tiros"],
        "escudo": PREDEFINICOES_JOGADOR["escudos"],
        "estado_jogador": "NORMAL",

        "nave_mae": {
            "x": PREDEFINICAO_NAVE_MAE["x_nave_mae"],
            "y": PREDEFINICAO_NAVE_MAE["y_nave_mae"],
            "velocidade_x_nave_mae": PREDEFINICAO_NAVE_MAE["velocidade_x_nave_mae"],
            "vida": PREDEFINICAO_NAVE_MAE["vida_nave_mae"],
            "maximo_vidas": PREDEFINICAO_NAVE_MAE["maximo_vidas_nave_mae"],
            "ativo": False,
            "derrotado": False,
            "nucleo_quebrado": False,
            "regeneracao": False,
            "pulsando": False,
            "pulso_tempo": 0
        },

        "patrulheiros": [],
        "ataques_nave_mae": [],
        "asteroides": [],
        "sentinelas": [],

        "particulas": [],
        "itens": [],
        "lasers": [],

        "zona_y_limite": PREDEFINICOES_JOGO["zona_y_limite"],
        "tempo_zona": 0,
        "fim_tempo": 0,
        "tempo_fora_zona": 0,
        "mensagem_tempo": 0,
        "mensagem_cor": PREDEFINICOES_JOGO["mensagem_cor"],
        "mensagem_texto": "",
    }

    dados["asteroides"] = [criar_asteroide(dados["fase"]) for _ in range(4)]

    return dados

def subir_fase (dados, tempo):
    """"""

    if dados["fase"] < PREDEFINICOES_JOGO["fase_final"] and dados["pontos"] >= dados["fase"] * \
            PREDEFINICOES_JOGO["pontos_fase"]:
        dados["fase"] += 1
        if dados["fase"] == PREDEFINICOES_JOGO["fase_final"]:
            dados["nave_mae"]["ativo"] = True
            pygame.time.set_timer(tempo, PREDEFINICOES_JOGO["tempo_fase"])
            dados["asteroides"].clear()