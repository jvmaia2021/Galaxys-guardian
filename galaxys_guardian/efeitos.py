import pygame

# --- Funções de Desenho ---
def desenhar_triangulo(surface, cor, centro, tamanho, direcao="CIMA"):
    x, y = centro
    if direcao == "CIMA":
        coordenadas = [(x, y - tamanho), (x - tamanho, y + tamanho), (x + tamanho, y + tamanho)]
    elif direcao == "DIREITA":
        coordenadas = [(x + tamanho, y), (x - tamanho, y - tamanho), (x - tamanho, y + tamanho)]
    elif direcao == "ESQUERDA":
        coordenadas = [(x - tamanho, y), (x + tamanho, y - tamanho), (x + tamanho, y + tamanho)]
    pygame.draw.polygon(surface, cor, coordenadas)
