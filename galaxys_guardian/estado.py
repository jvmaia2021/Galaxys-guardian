"""Reúne as funções do estado inicial de uma partida e da lógica para subir de fase."""

from config import PREDEFINICAO_JOGO, PREDEFINICAO_JOGADOR
from config import PREDEFINICAO_NAVE_MAE
from inimigos import criar_asteroide

# --- Padrão de início ---

def reiniciar_jogo():
    """Cria e retorna o estado inicial de uma nova partida."""

    dados = {
        "nave_x": PREDEFINICAO_JOGADOR["x_jogador"],
        "nave_y": PREDEFINICAO_JOGADOR["y_jogador"],
        "vidas": PREDEFINICAO_JOGADOR["vidas_jogador_inicial"],
        "maximo_vidas": PREDEFINICAO_JOGADOR["vidas_jogador_maximo"],
        "pontos": PREDEFINICAO_JOGO["pontos"],
        "fase": PREDEFINICAO_JOGO["fase"],
        "tiros": PREDEFINICAO_JOGADOR["tiros"],
        "plasma_tiros": PREDEFINICAO_JOGADOR["plasma_tiros"],
        "escudo": PREDEFINICAO_JOGADOR["escudo"],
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

        "zona_y_limite": PREDEFINICAO_JOGO["zona_y_limite"],
        "tempo_zona": 0,
        "fim_tempo": 0,
        "tempo_fora_zona": 0,
        "mensagem_tempo": 0,
        "mensagem_cor": PREDEFINICAO_JOGO["mensagem_cor"],
        "mensagem_texto": "",
    }

    dados["asteroides"] = [criar_asteroide(dados["fase"]) for _ in range(4)]

    return dados

def subir_fase(dados):
    """Verifica as condições para subir de fase e retorna verdadeiro quando são atingidas."""

    if dados["fase"] < PREDEFINICAO_JOGO["fase_final"] and dados["pontos"] >= dados["fase"] * \
            PREDEFINICAO_JOGO["pontos_fase"]:
        dados["fase"] += 1
        if dados["fase"] == PREDEFINICAO_JOGO["fase_final"]:
            dados["nave_mae"]["ativo"] = True
            dados["asteroides"].clear()

            return True

    return False