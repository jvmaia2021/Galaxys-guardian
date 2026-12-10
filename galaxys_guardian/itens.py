"""Reúne as funções de criação, atualização e desenho dos itens."""

import random

import pygame

from config import LARGURA, ALTURA
from config import BRANCO, AMARELO, VERDE, CIANO, LARANJA, ROSA

# --- Funções ---
def criar_item(dados, emergencia_vida=False):
    """Cria um item aleatório ou um item de vida em situações de emergência."""

    if emergencia_vida:
        return {"x": random.randint(50, LARGURA - 50), "y": -50, "velocidade": 4, "tipo_item": "VIDA"}

    opcoes = ["PONTOS", "TIRO"]

    if dados["vidas"] < dados["maximo_vidas"]:
        opcoes.append("VIDA")

    if dados["escudo"] < 15:
        opcoes.append("ESCUDO")

    if dados["plasma_tiros"] < 10:
        opcoes.append("PLASMA")

    tipo_item = random.choice(opcoes)

    return {"x": random.randint(50, LARGURA - 50), "y": -50, "velocidade": 4, "tipo_item": tipo_item}


def atualizar_itens(dados, retangulo_jogador):
    """Move os itens, aplica seus efeitos após a coleta e remove os que saem da tela."""

    for item in dados["itens"][:]:
        item["y"] += item["velocidade"]
        if retangulo_jogador.colliderect(pygame.Rect(item["x"], item["y"], 20, 20)):
            if item["tipo_item"] == "VIDA":
                dados["vidas"] = min(dados["maximo_vidas"], dados["vidas"] + 1)

            elif item["tipo_item"] == "TIRO":
                dados["tiros"] += 15

            elif item["tipo_item"] == "PONTOS":
                dados["pontos"] += 80

            elif item["tipo_item"] == "ESCUDO":
                dados["escudo"] = min(15, dados["escudo"] + 5)

            elif item["tipo_item"] == "PLASMA":
                dados["plasma_tiros"] = 10
                dados["mensagem_texto"] = "AMPLIFICADOR DE PLASMA ATIVADO!"
                dados["mensagem_cor"] = ROSA
                dados["mensagem_tempo"] = 2.5

            dados["itens"].remove(item)

        elif item["y"] > ALTURA:
            dados["itens"].remove(item)

def desenhar_itens(tela, dados):
    """Desenha os itens na tela com cores correspondentes a cada categoria."""

    for item in dados["itens"]:
        if item["tipo_item"] == "VIDA":
            cor = VERDE

        elif item["tipo_item"] == "PONTOS":
            cor = AMARELO

        elif item["tipo_item"] == "ESCUDO":
            cor = LARANJA

        elif item["tipo_item"] == "TIRO":
            cor = CIANO

        elif item["tipo_item"] == "PLASMA":
            cor = ROSA

        pygame.draw.rect(tela, cor, (item["x"], item["y"], 20, 20))
        pygame.draw.rect(
            tela,
            BRANCO,
            (item["x"] + 4, item["y"] + 4, 12, 12)
        )