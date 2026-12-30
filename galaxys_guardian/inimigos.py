"""Reúne as funções que controlam o comportamento dos inimigos."""

import random
import time
import math

import pygame

from config import LARGURA, ALTURA
from config import BRANCO, VERMELHO, AZUL, VERDE, ROXO
from efeitos import desenhar_triangulo
from jogador import levar_dano

# --- Funções ---
def criar_asteroide(fase=1):
    """Cria um asteroide com tamanho e velocidade definidos pela fase."""

    velocidade_progressiva = 4 + (fase * 0.8)
    variacao_tamanho = random.randint(0, 7)
    tamanho = 30 + variacao_tamanho

    return {"x": random.randint(0, LARGURA - tamanho), "y": random.randint(-600, -50),
            "velocidade": random.uniform(velocidade_progressiva, velocidade_progressiva + 2), "tamanho": tamanho}


def criar_patrulheiro(fase=1):
    """Cria um patrulheiro com posição e direção de entrada aleatórias."""

    direcao = random.choice([1, -1])
    x_inicial = -100 if direcao == 1 else LARGURA + 100

    return {
        "x": x_inicial,
        "y": random.randint(50, ALTURA - 220),
        "velocidade_x": (5 + (fase * 0.6)) * direcao,
        "direcao": direcao}


def criar_sentinela(fase=1):
    """Cria uma sentinela com velocidade vertical definida pela fase."""

    velocidade_progressiva = 2 + (fase * 0.17)

    return {
        "x": random.randint(50, LARGURA - 50),
        "y": -40,
        "velocidade_y": velocidade_progressiva,
        "velocidade_x": 0
    }

def sortear_sentinela(dados):
    """Faz um sorteio para que uma sentinela apareça."""

    chance_sentinela = 0.001 if dados["nave_mae"]["ativo"] else 0.0005
    if random.random() < chance_sentinela:
        dados["sentinelas"].append(criar_sentinela(dados["fase"]))
        dados["mensagem_texto"] = "CUIDADO: SENTINELA DETECTADA!"
        dados["mensagem_cor"] = ROXO
        dados["mensagem_tempo"] = 2

def atualizar_asteroides(dados, retangulo_jogador):
    """Move os asteroides, verifica colisões e reposiciona os que saem da tela."""

    if not dados["nave_mae"]["ativo"]:
        for asteroide in dados["asteroides"]:
            asteroide["y"] += asteroide["velocidade"]
            if asteroide["y"] > ALTURA: asteroide.update(criar_asteroide(dados["fase"])); dados["pontos"] += 1

            if retangulo_jogador.colliderect(pygame.Rect(asteroide["x"], asteroide["y"], asteroide["tamanho"], asteroide["tamanho"])):
                levar_dano(dados)
                asteroide.update(criar_asteroide(dados["fase"]))

def atualizar_patrulheiro(dados, retangulo_jogador):
    """Gera e movimenta patrulheiros, removendo-os após colisões ou saída da tela."""

    if dados["fase"] >= 2 and not dados["nave_mae"]["ativo"] and len(dados["patrulheiros"]) < 3:
        if random.random() < 0.01: dados["patrulheiros"].append(criar_patrulheiro(dados["fase"]))

    for patrulheiro in dados["patrulheiros"][:]:
        patrulheiro["x"] += patrulheiro["velocidade_x"]
        diferenca_y = dados["nave_y"] - patrulheiro["y"]
        if abs(diferenca_y) > 5: patrulheiro["y"] += (1.5 + (dados["fase"] * 0.2)) if diferenca_y > 0 else -(
                1.5 + (dados["fase"] * 0.2))

        if retangulo_jogador.colliderect(pygame.Rect(patrulheiro["x"] - 15, patrulheiro["y"] - 15, 30, 30)):
            levar_dano(dados)
            dados["patrulheiros"].remove(patrulheiro)

        elif patrulheiro["x"] > LARGURA + 150 or patrulheiro["x"] < -150:
            dados["patrulheiros"].remove(patrulheiro)

def atualizar_sentinela(dados, retangulo_jogador):
    """Move as sentinelas e verifica colisões com o jogador e os limites da tela."""

    for sentinela in dados["sentinelas"][:]:
        dx = 0
        dy = sentinela["velocidade_y"]
        sentinela["y"] += dy
        diferenca_x = dados["nave_x"] - sentinela["x"]

        if abs(diferenca_x) > 5:
            dx = 1 if diferenca_x > 0 else -1
            sentinela["x"] += dx

        sentinela["dx"] = dx
        sentinela["dy"] = dy

        if retangulo_jogador.colliderect(pygame.Rect(sentinela["x"] - 12, sentinela["y"] - 12, 24, 24)):
            dados["tiros"] = max(0, dados["tiros"] - 15)
            dados["sentinelas"].remove(sentinela)

        elif sentinela["y"] > ALTURA + 40:
            dados["sentinelas"].remove(sentinela)

def atualizar_nave_mae(dados, delta_tempo, retangulo_jogador):
    """Atualiza a movimentação, regeneração e ataques da nave-mãe, verificando colisões."""

    if dados["nave_mae"]["ativo"]:
        if dados["nave_mae"]["y"] < 60:
            dados["nave_mae"]["y"] += 1

        else:
            dados["nave_mae"]["x"] += dados["nave_mae"]["velocidade_x_nave_mae"]
            if dados["nave_mae"]["x"] <= 0 or dados["nave_mae"]["x"] >= LARGURA - 100:
                dados["nave_mae"]["velocidade_x_nave_mae"] *= -1

            if (0 < dados["nave_mae"]["vida"] <= 15 and
                    not dados["nave_mae"]["regeneracao"]):

                dados["nave_mae"]["regeneracao"] = True

                if random.random() < 0.3:
                    regeneracao = random.randint(10, 30)
                    dados["nave_mae"]["vida"] = min(dados["nave_mae"]["maximo_vidas"], dados["nave_mae"]["vida"] + regeneracao)
                    dados["nave_mae"]["pulsando"] = True
                    dados["nave_mae"]["pulso_tempo"] = 2.0
                    dados["mensagem_texto"] = "A Nave-Mãe parece estar se recuperando..."
                    dados["mensagem_cor"] = VERDE
                    dados["mensagem_tempo"] = 2.5

            if dados["nave_mae"]["pulsando"]:
                dados["nave_mae"]["pulso_tempo"] -= delta_tempo
                if dados["nave_mae"]["pulso_tempo"] <= 0:
                    dados["nave_mae"]["pulsando"] = False

        for ataque in dados["ataques_nave_mae"][:]:
            ataque["y"] += ataque["velocidade_y"]
            ataque["x"] += ataque["velocidade_x_nave_mae"]
            if retangulo_jogador.colliderect(pygame.Rect(ataque["x"], ataque["y"], 15, 15)):
                levar_dano(dados)
                dados["ataques_nave_mae"].remove(ataque)

            elif ataque["y"] > ALTURA:
                dados["ataques_nave_mae"].remove(ataque)

def disparar_ataque_nave_mae(dados):
    """Dispara uma sequência de projéteis com diferentes trajetórias horizontais."""

    for i in range(-2, 3):
        dados["ataques_nave_mae"].append(
            {"x": dados["nave_mae"]["x"] + 50, "y": dados["nave_mae"]["y"] + 100, "velocidade_y": 7, "velocidade_x_nave_mae": i * 2})

def desenhar_inimigos(tela, dados):
    """Desenha os asteroides, patrulheiros e sentinelas na tela."""

    for asteroide in dados["asteroides"]:
        pygame.draw.rect(tela, VERMELHO, (asteroide["x"], asteroide["y"], asteroide["tamanho"], asteroide["tamanho"]))
        pygame.draw.rect(tela, BRANCO, (asteroide["x"], asteroide["y"], asteroide["tamanho"], asteroide["tamanho"]), 1)

    for patrulheiro in dados["patrulheiros"]:
        desenhar_triangulo(tela, AZUL, (patrulheiro["x"], patrulheiro["y"]), 15, "DIREITA" if patrulheiro["direcao"] == 1 else "ESQUERDA")

    for sentinela in dados["sentinelas"]:
        if abs(sentinela.get("dx", 0)) > abs(sentinela.get("dy", 1)):
            direcao = "DIREITA" if sentinela.get("dx", 0) > 0 else "ESQUERDA"

        else:
            direcao = "CIMA"

        desenhar_triangulo(
            tela,
            ROXO,
            (int(sentinela["x"]), int(sentinela["y"])),
            12,
            direcao
        )

def desenhar_nave_mae(tela, dados, estado_jogo):
    """Desenha a nave-mãe, seu núcleo, sua barra de vida, seus projéteis e sua explosão."""

    if estado_jogo == 'VITORIA_ESPERA':
        pygame.draw.rect(tela, ROXO, (dados["nave_mae"]["x"], dados["nave_mae"]["y"], 100, 100))

    elif dados["nave_mae"]["ativo"] and estado_jogo == 'JOGANDO':
        transparencia_nave_mae = 255
        if dados["nave_mae"]["pulsando"]:
            transparencia_nave_mae = int(200 + 55 * math.sin(time.time() * 8))

        nave_mae_superficie = pygame.Surface((100, 100))
        nave_mae_superficie.set_alpha(transparencia_nave_mae)
        nave_mae_superficie.fill(ROXO)
        tela.blit(nave_mae_superficie, (dados["nave_mae"]["x"], dados["nave_mae"]["y"]))

        if not dados["nave_mae"]["nucleo_quebrado"]:
            pygame.draw.rect(
                tela,
                BRANCO,
                (dados["nave_mae"]["x"] + 20, dados["nave_mae"]["y"] + 20, 60, 60),
                3
            )

        barra_x = LARGURA // 2 - 100
        barra_y = 10
        largura_total = 200
        pygame.draw.rect(tela, VERMELHO, (barra_x, barra_y, largura_total, 8))
        pygame.draw.rect(
            tela,
            VERDE,
            (barra_x, barra_y, largura_total * (dados["nave_mae"]["vida"] / dados["nave_mae"]["maximo_vidas"]), 8)
        )

        for ataque in dados["ataques_nave_mae"]:
            pygame.draw.circle(tela, VERMELHO, (int(ataque["x"]), int(ataque["y"])), 7)