import random

import pygame

from config import LARGURA, ALTURA
from config import BRANCO, AMARELO, VERDE, CIANO, LARANJA, ROSA

def criar_item(dados, emergencia_vida=False):
    # 1. Se for emergência (vidas <= 2), prioridade total para Vida
    if emergencia_vida:
        return {"x": random.randint(50, LARGURA - 50), "y": -50, "vel": 4, "tipo": "VIDA"}

    # 2. Criamos a lista de possibilidades (pool)
    pool = ["PONTOS", "TIRO"]  # Itens que sempre podem cair

    # 3. Adicionamos os outros APENAS se não estiverem lotados
    if dados["vidas"] < dados["vidas_max"]:
        pool.append("VIDA")

    if dados["escudo"] < 15:
        pool.append("ESCUDO")

    if dados["plasma_tiros"] < 10:
        pool.append("PLASMA")

    # 4. Sorteia um dos itens permitidos
    tipo = random.choice(pool)

    return {"x": random.randint(50, LARGURA - 50), "y": -50, "vel": 4, "tipo": tipo}


def atualizar_itens(dados, rect_p):             # move, confere a batida, apaga
    # Itens
    for it in dados["lista_itens"][:]:
        it["y"] += it["vel"]
        if rect_p.colliderect(pygame.Rect(it["x"], it["y"], 20, 20)):
            if it["tipo"] == "VIDA":
                dados["vidas"] = min(dados["vidas_max"], dados["vidas"] + 1)
            elif it["tipo"] == "TIRO":
                dados["tiros"] += 15
            elif it["tipo"] == "PONTOS":
                dados["pontos"] += 80
            elif it["tipo"] == "ESCUDO":
                dados["escudo"] = min(15, dados["escudo"] + 5)
            elif it["tipo"] == "PLASMA":
                dados["plasma_tiros"] = 10
                dados["msg_texto"] = "AMPLIFICADOR DE PLASMA ATIVADO!"
                dados["msg_cor"] = ROSA
                dados["msg_timer"] = 2.5

            dados["lista_itens"].remove(it)

        elif it["y"] > ALTURA:
            dados["lista_itens"].remove(it)

def desenhar_itens(tela, dados):                # o quadrado colorido com o núcleo branco
    for it in dados["lista_itens"]:
        if it["tipo"] == "VIDA":
            c = VERDE
        elif it["tipo"] == "PONTOS":
            c = AMARELO
        elif it["tipo"] == "ESCUDO":
            c = LARANJA
        elif it["tipo"] == "TIRO":
            c = CIANO
        elif it["tipo"] == "PLASMA":
            c = ROSA
        pygame.draw.rect(tela, c, (it["x"], it["y"], 20, 20))
        # Núcleo branco central (identidade visual clássica)
        pygame.draw.rect(
            tela,
            BRANCO,
            (it["x"] + 4, it["y"] + 4, 12, 12)
        )