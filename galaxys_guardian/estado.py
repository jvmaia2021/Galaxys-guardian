"""Cria o estado inicial de uma partida"""

from config import LARGURA, ALTURA, ROSA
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
        "asteroides": [],
        "patrulheiros": [], "itens": [], "lasers": [], "ataques_nave_mae": [], "particulas": [], "sentinelas": [],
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