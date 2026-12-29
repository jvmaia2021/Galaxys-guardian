"""Cria o estado inicial de uma partida"""

import pygame

from config import LARGURA, ALTURA, ROSA
from config import PREDEFINICOES_JOGABILIDADE
from inimigos import criar_asteroide


# --- Padrão de início ---

def reiniciar_jogo():
    """Cria e retorna o estado inicial de uma nova partida."""

    dados = {
        "nave_x": LARGURA // 2, "nave_y": ALTURA // 2,
        "vidas": 5, "pontos": 0, "fase": 1, "tiros": 10, "escudo": 5,
        "maximo_vidas": 5,
        "nave_mae": {
            "x": LARGURA // 2 - 50,
            "y": -150,
            "vida": 100,
            "maximo_vidas": 100,
            "ativo": False,
            "velocidade_x_nave_mae": 5,
            "derrotado": False,
            "nucleo_quebrado": False,
            "pulsando": False,
            "pulso_tempo": 0,
            "regeneracao": False
        },
        "particulas": [],
        "patrulheiros": [], "itens": [], "lasers": [], "ataques_nave_mae": [],"asteroides": [], "sentinelas": [],
        "tempo_zona": 0,
        "fim_tempo": 0,
        "tempo_fora_zona": 0,
        "estado_jogador": "NORMAL",
        "zona_y_limite": ALTURA - 80,
        "plasma_tiros": 0,
        "mensagem_tempo": 0,
        "mensagem_texto": "",
        "mensagem_cor": ROSA,

    }

    dados["asteroides"] = [criar_asteroide(dados["fase"]) for _ in range(4)]

    return dados

def subir_fase (dados, TEMPO_ATAQUE_NAVE_MAE):
    if dados["fase"] < PREDEFINICOES_JOGABILIDADE["fase_final"] and dados["pontos"] >= dados["fase"] * \
            PREDEFINICOES_JOGABILIDADE["pontos_fase"]:
        dados["fase"] += 1
        if dados["fase"] == PREDEFINICOES_JOGABILIDADE["fase_final"]:
            dados["nave_mae"]["ativo"] = True
            pygame.time.set_timer(TEMPO_ATAQUE_NAVE_MAE, 1000)
            dados["asteroides"].clear()