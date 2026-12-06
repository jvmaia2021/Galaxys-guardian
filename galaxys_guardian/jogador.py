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


def mover_jogador(dados, estado_jogo):    # setas e WASD, e o limite da tela
    if estado_jogo == 'PLAYING':  # <--- ESTA É A TRAVA
        teclas = pygame.key.get_pressed()
        v = 8
        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:  dados["nave_x"] -= v
        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]: dados["nave_x"] += v
        if teclas[pygame.K_UP] or teclas[pygame.K_w]:    dados["nave_y"] -= v
        if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:  dados["nave_y"] += v

        # Mantenha o limite da tela e a lógica da zona de conforto aqui dentro também!
        dados["nave_x"] = max(20, min(LARGURA - 20, dados["nave_x"]))
        dados["nave_y"] = max(20, min(ALTURA - 20, dados["nave_y"]))

def atirar(dados, evento):                   # cria o laser e gasta o tiro
    if evento.key == pygame.K_SPACE and dados["tiros"] > 0 and dados["estado"] != "PENALIZADO":
        dados["lista_lasers"].append({
            "x": dados["nave_x"],
            "y": dados["nave_y"] - 20,
            "vel": 14,
            "plasma": dados["plasma_tiros"] > 0
        })

        dados["tiros"] -= 1
        if dados["plasma_tiros"] > 0:
            dados["plasma_tiros"] -= 1

#def atualizar_zona(dados, dt):       # tudo da Zona de Conforto
#def desenhar_jogador(tela, dados, agora)