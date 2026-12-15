"""Reúne as funções responsáveis pelos efeitos visuais."""

import random

import pygame

from config import LARGURA, ALTURA

# --- Funções de criação ---

def criar_particulas(predefinicoes, dados, posicao_x, posicao_y):
    """Recebe as predefiniciões de particulas, devolve as particulas ao dicionário"""

    for _ in range(predefinicoes["quantidade"]):

        velocidade_x = random.uniform(predefinicoes["velocidade_minima_x"], predefinicoes["velocidade_maxima_x"])
        velocidade_y = random.uniform(predefinicoes["velocidade_minima_y"], predefinicoes["velocidade_maxima_y"])
        tempo_vida = random.uniform(predefinicoes["tempo_vida_minimo"], predefinicoes["tempo_vida_maximo"])

        dados["particulas"].append({
            "x": posicao_x + predefinicoes["variacao_centro"],
            "y": posicao_y + predefinicoes["variacao_centro"],
            "velocidade_x": velocidade_x,
            "velocidade_y": velocidade_y,
            "tempo_vida": tempo_vida,
            "cor": predefinicoes["cor"]
        })

def criar_estrelas():
    estrelas = []

    for _ in range(50):
        estrelas.append({
            "x": random.randint(0, LARGURA),
            "y": random.randint(0, ALTURA),
            "velocidade": random.randint(1, 3)
        })

    return estrelas

# --- Funções de desenho ---
def desenhar_triangulo(tela, cor, centro, tamanho, direcao="CIMA"):
    """Desenha um triângulo com orientação, cor e tamanho definidos."""

    x, y = centro
    if direcao == "CIMA":
        coordenadas = [(x, y - tamanho), (x - tamanho, y + tamanho), (x + tamanho, y + tamanho)]

    elif direcao == "DIREITA":
        coordenadas = [(x + tamanho, y), (x - tamanho, y - tamanho), (x - tamanho, y + tamanho)]

    elif direcao == "ESQUERDA":
        coordenadas = [(x - tamanho, y), (x + tamanho, y - tamanho), (x + tamanho, y + tamanho)]
    pygame.draw.polygon(tela, cor, coordenadas)

