"""Agrupa as funções de desenho"""

import pygame

# --- Funções de Desenho ---
def desenhar_triangulo(tela, cor, centro, tamanho, direcao="CIMA"):
    """Define as regras para desenhar triângulos"""

    x, y = centro
    if direcao == "CIMA":
        coordenadas = [(x, y - tamanho), (x - tamanho, y + tamanho), (x + tamanho, y + tamanho)]

    elif direcao == "DIREITA":
        coordenadas = [(x + tamanho, y), (x - tamanho, y - tamanho), (x - tamanho, y + tamanho)]

    elif direcao == "ESQUERDA":
        coordenadas = [(x - tamanho, y), (x + tamanho, y - tamanho), (x + tamanho, y + tamanho)]
    pygame.draw.polygon(tela, cor, coordenadas)
