"""Reúne as funções responsáveis pelos efeitos visuais."""

import random

import pygame

from config import LARGURA, ALTURA

# --- Funções de criação ---

def criar_particulas(dados, predefinicoes, posicao_x, posicao_y):
    """Recebe as predefinições de partículas, devolve as partículas ao dicionário."""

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
            "cor": predefinicoes["cor"],
            "raio": predefinicoes["raio"],
            "espessura": predefinicoes["espessura"]
        })

def criar_estrelas(predefinicoes):
    """Recebe as predefinições de estrelas, devolve as estrelas à lista."""

    estrelas = []

    for _ in range(predefinicoes["quantidade"]):
        posicao_x = random.randint(predefinicoes["posicao_x_minima"], predefinicoes["posicao_x_maxima"])
        posicao_y = random.randint(predefinicoes["posicao_y_minima"], predefinicoes["posicao_y_maxima"])
        velocidade = random.randint(predefinicoes["velocidade_minima"], predefinicoes["velocidade_maxima"])

        estrelas.append({
            "x": posicao_x,
            "y": posicao_y,
            "velocidade": velocidade,
            "cor": predefinicoes["cor"],
            "raio": predefinicoes["raio"],
            "espessura": predefinicoes["espessura"]
        })

    return estrelas

# --- Funções de desenho polígonos ---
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

def desenhar_circulo(tela, circulo):
    """Desenha um círculo com as predefinições."""

    cor = circulo["cor"]
    coordenada_x = circulo["x"]
    coordenada_y = circulo["y"]
    raio = circulo["raio"]
    espessura = circulo["espessura"]

    pygame.draw.circle(tela, cor, (coordenada_x, coordenada_y), raio, espessura)

# --- Funções de desenho e atualização de efeitos ---
def desenhar_estrelas(tela, estrelas):
    """Desenha círculos com velocidade e posição definidos."""

    for estrela in estrelas:
        estrela["y"] += estrela["velocidade"]
        if estrela["y"] > ALTURA:
            estrela["y"] = 0
            estrela["x"] = random.randint(0, LARGURA)

        desenhar_circulo(tela, estrela)

def desenhar_particulas(tela, dados):
    """Desenha círculos com velocidade e direção definidos."""

    for particula in dados["particulas"][:]:
        particula["x"] += particula.get("velocidade_x", 0)
        particula["y"] += particula.get("velocidade_y", 0)
        particula["tempo_vida"] -= 1
        desenhar_circulo(tela, particula)
        if particula["tempo_vida"] <= 0:
            dados["particulas"].remove(particula)

def preparar_explosao_final(dados, predefinicao_tempo, predefinicao_particulas, posicao_x, posicao_y):
    """Limpa as partículas existentes e cria as partículas de explosão após o final da partida."""

    dados["fim_tempo"] = predefinicao_tempo
    dados["particulas"].clear()
    criar_particulas(dados, predefinicao_particulas, posicao_x, posicao_y)
