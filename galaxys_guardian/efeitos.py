import pygame
from config import BRANCO

# --- Funções de Desenho ---
def desenhar_triangulo(surface, cor, centro, tamanho, direcao="CIMA"):
    x, y = centro
    if direcao == "CIMA":
        pts = [(x, y - tamanho), (x - tamanho, y + tamanho), (x + tamanho, y + tamanho)]
    elif direcao == "DIREITA":
        pts = [(x + tamanho, y), (x - tamanho, y - tamanho), (x - tamanho, y + tamanho)]
    elif direcao == "ESQUERDA":
        pts = [(x - tamanho, y), (x + tamanho, y - tamanho), (x + tamanho, y + tamanho)]
    pygame.draw.polygon(surface, cor, pts)
