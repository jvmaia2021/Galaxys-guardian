import random

import pygame

from config import LARGURA, ALTURA
from config import BRANCO, AMARELO, VERDE, CIANO, LARANJA, ROSA

def criar_item(dados, emergencia_vida=False):
    # 1. Se for emergência (vidas <= 2), prioridade total para Vida
    if emergencia_vida:
        return {"x": random.randint(50, LARGURA - 50), "y": -50, "velocidade": 4, "tipo_item": "VIDA"}

    # 2. Criamos a lista de possibilidades (opcoes)
    opcoes = ["PONTOS", "TIRO"]  # Itens que sempre podem cair

    # 3. Adicionamos os outros APENAS se não estiverem lotados
    if dados["vidas"] < dados["maximo_vidas"]:
        opcoes.append("VIDA")

    if dados["escudo"] < 15:
        opcoes.append("ESCUDO")

    if dados["plasma_tiros"] < 10:
        opcoes.append("PLASMA")

    # 4. Sorteia um dos itens permitidos
    tipo_item = random.choice(opcoes)

    return {"x": random.randint(50, LARGURA - 50), "y": -50, "velocidade": 4, "tipo_item": tipo_item}


def atualizar_itens(dados, triangulo_jogador):             # move, confere a batida, apaga
    # Itens
    for it in dados["itens"][:]:
        it["y"] += it["velocidade"]
        if triangulo_jogador.colliderect(pygame.Rect(it["x"], it["y"], 20, 20)):
            if it["tipo_item"] == "VIDA":
                dados["vidas"] = min(dados["maximo_vidas"], dados["vidas"] + 1)
            elif it["tipo_item"] == "TIRO":
                dados["tiros"] += 15
            elif it["tipo_item"] == "PONTOS":
                dados["pontos"] += 80
            elif it["tipo_item"] == "ESCUDO":
                dados["escudo"] = min(15, dados["escudo"] + 5)
            elif it["tipo_item"] == "PLASMA":
                dados["plasma_tiros"] = 10
                dados["mensagem_texto"] = "AMPLIFICADOR DE PLASMA ATIVADO!"
                dados["mensagem_cor"] = ROSA
                dados["mensagem_tempo"] = 2.5

            dados["itens"].remove(it)

        elif it["y"] > ALTURA:
            dados["itens"].remove(it)

def desenhar_itens(tela, dados):                # o quadrado colorido com o núcleo branco
    for it in dados["itens"]:
        if it["tipo_item"] == "VIDA":
            c = VERDE
        elif it["tipo_item"] == "PONTOS":
            c = AMARELO
        elif it["tipo_item"] == "ESCUDO":
            c = LARANJA
        elif it["tipo_item"] == "TIRO":
            c = CIANO
        elif it["tipo_item"] == "PLASMA":
            c = ROSA
        pygame.draw.rect(tela, c, (it["x"], it["y"], 20, 20))
        # Núcleo branco central (identidade visual clássica)
        pygame.draw.rect(
            tela,
            BRANCO,
            (it["x"] + 4, it["y"] + 4, 12, 12)
        )