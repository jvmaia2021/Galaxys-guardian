import pygame
from config import LARGURA, ALTURA
from config import PRETO, BRANCO, VERMELHO, AZUL, AMARELO, VERDE, CIANO, ROXO, LARANJA, ROSA
from efeitos import desenhar_triangulo

def levar_dano(dados):
    # só age se dados["estado"] == "NORMAL"
    # com escudo: tira 1 de escudo e 20 pontos (nunca abaixo de 0)
    # sem escudo: tira 1 vida
    if dados["estado"] == "NORMAL":
        if dados["escudo"] > 0:
            dados["escudo"] -= 1;
            dados["pontos"] = max(0, dados["pontos"] - 20)
        else:
            dados["vidas"] -= 1


#def mover_jogador(dados, teclas):    # setas e WASD, e o limite da tela
#def atirar(dados):                   # cria o laser e gasta o tiro
#def atualizar_zona(dados, dt):       # tudo da Zona de Conforto
#def desenhar_jogador(tela, dados, agora)