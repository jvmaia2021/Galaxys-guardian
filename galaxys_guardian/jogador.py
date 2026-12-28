"""Reúne as funções que controlam o comportamento do jogador."""

import pygame

from config import LARGURA, ALTURA
from config import BRANCO, AMARELO
from config import predefinicao_aura_escudo, predefinicao_aura_tiro, predefinicao_aura_plasma
from config import PREDEFINICOES_JOGADOR
from efeitos import desenhar_triangulo, desenhar_circulo

# --- Funções ---

def levar_dano(dados):
    """Aplica o dano recebido, consumindo escudo ou vida e descontando pontos."""

    if dados["estado_jogador"] == "NORMAL":
        if dados["escudo"] > 0:
            dados["escudo"] -= 1
            dados["pontos"] = max(0, dados["pontos"] - 20)

        else:
            dados["vidas"] -= 1


def mover_jogador(dados, estado_jogo):
    """Move o jogador conforme as teclas pressionadas, respeitando os limites da tela."""

    if estado_jogo == 'JOGANDO':
        teclas = pygame.key.get_pressed()
        velocidade = 8
        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:  dados["nave_x"] -= velocidade

        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]: dados["nave_x"] += velocidade

        if teclas[pygame.K_UP] or teclas[pygame.K_w]:    dados["nave_y"] -= velocidade

        if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:  dados["nave_y"] += velocidade

        dados["nave_x"] = max(20, min(LARGURA - 20, dados["nave_x"]))
        dados["nave_y"] = max(20, min(ALTURA - 20, dados["nave_y"]))

def atirar(dados, evento):
    """Dispara um laser quando há munição disponível e o jogador não está penalizado."""

    if evento.key == pygame.K_SPACE and dados["tiros"] > 0 and dados["estado_jogador"] != "PENALIZADO":
        dados["lasers"].append({
            "x": dados["nave_x"],
            "y": dados["nave_y"] - 20,
            "velocidade": 14,
            "plasma": dados["plasma_tiros"] > 0
        })

        dados["tiros"] -= 1

        if dados["plasma_tiros"] > 0:
            dados["plasma_tiros"] -= 1

def atualizar_zona(dados, delta_tempo):
    """Controla a permanência do jogador na zona de conforto e aplica ou remove penalidades."""

    if dados["nave_y"] > dados["zona_y_limite"]:
        dados["tempo_zona"] += delta_tempo
        dados["tempo_fora_zona"] = 0

        if dados["tempo_zona"] >= 6:
            dados["estado_jogador"] = "PENALIZADO"
            dados["pontos"] = max(0, dados["pontos"] - 0.2)

    else:
        if dados["tempo_zona"] > 0:
            dados["tempo_fora_zona"] += delta_tempo

            if dados["estado_jogador"] == "NORMAL" and dados["tempo_fora_zona"] >= 1:
                dados["tempo_zona"] = 0
                dados["tempo_fora_zona"] = 0

            elif dados["estado_jogador"] == "PENALIZADO" and dados["tempo_fora_zona"] >= 3:
                dados["estado_jogador"] = "NORMAL"
                dados["tempo_zona"] = 0
                dados["tempo_fora_zona"] = 0

def desenhar_jogador(tela, dados, agora):
    """Desenha a nave do jogador e suas auras de proteção e munição."""

    cor_jogador = PREDEFINICOES_JOGADOR["cor_jogador"]
    if dados["estado_jogador"] != "NORMAL" and (int(agora * 10) % 2 == 0):
        cor_jogador = PREDEFINICOES_JOGADOR["cor_jogador_penalizado"]

    if dados["escudo"] > 0:
        escudos = {
            "cor": predefinicao_aura_escudo["cor"],
            "x": int(dados["nave_x"]),
            "y": int(dados["nave_y"]),
            "raio": predefinicao_aura_escudo["raio"],
            "espessura": predefinicao_aura_escudo["espessura"]
        }

        desenhar_circulo(tela, escudos)

    if dados["tiros"] > 0:
        if dados["plasma_tiros"] > 0:
            plasmas = {
                "cor": predefinicao_aura_plasma["cor"],
                "x": int(dados["nave_x"]),
                "y": int(dados["nave_y"]),
                "raio": predefinicao_aura_plasma["raio"],
                "espessura": predefinicao_aura_plasma["espessura"]
            }

            desenhar_circulo(tela, plasmas)

        else:
            tiros = {
                "cor": predefinicao_aura_tiro["cor"],
                "x": int(dados["nave_x"]),
                "y": int(dados["nave_y"]),
                "raio": predefinicao_aura_tiro["raio"],
                "espessura": predefinicao_aura_tiro["espessura"]
            }

            desenhar_circulo(tela, tiros)

    desenhar_triangulo(
        tela,
        cor_jogador,
        (dados["nave_x"], dados["nave_y"]),
        PREDEFINICOES_JOGADOR["tamanho_jogador"],
        "CIMA"
    )