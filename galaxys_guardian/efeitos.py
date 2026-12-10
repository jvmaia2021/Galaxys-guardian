"""Reúne as funções responsáveis pelos efeitos visuais."""

import pygame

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
