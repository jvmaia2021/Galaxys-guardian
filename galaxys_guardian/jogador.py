import pygame

from config import LARGURA, ALTURA
from config import BRANCO, AMARELO, CIANO, LARANJA, ROSA
from efeitos import desenhar_triangulo

def levar_dano(dados):
    # só age se dados["estado_jogador"] == "NORMAL"
    # com escudo: tira 1 de escudo e 20 pontos (nunca abaixo de 0)
    # sem escudo: tira 1 vida
    if dados["estado_jogador"] == "NORMAL":
        if dados["escudo"] > 0:
            dados["escudo"] -= 1
            dados["pontos"] = max(0, dados["pontos"] - 20)
        else:
            dados["vidas"] -= 1


def mover_jogador(dados, estado_jogo):    # setas e WASD, e o limite da tela
    if estado_jogo == 'JOGANDO':  # <--- ESTA É A TRAVA
        teclas = pygame.key.get_pressed()
        velocidade = 8
        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:  dados["nave_x"] -= velocidade
        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]: dados["nave_x"] += velocidade
        if teclas[pygame.K_UP] or teclas[pygame.K_w]:    dados["nave_y"] -= velocidade
        if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:  dados["nave_y"] += velocidade

        # Mantenha o limite da tela e a lógica da zona de conforto aqui dentro também!
        dados["nave_x"] = max(20, min(LARGURA - 20, dados["nave_x"]))
        dados["nave_y"] = max(20, min(ALTURA - 20, dados["nave_y"]))

def atirar(dados, evento):                   # cria o laser e gasta o tiro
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

def atualizar_zona(dados, delta_tempo):       # tudo da Zona de Conforto
    if dados["nave_y"] > dados["zona_y_limite"]:
        dados["tempo_zona"] += delta_tempo
        dados["tempo_fora_zona"] = 0

        if dados["tempo_zona"] >= 6:
            dados["estado_jogador"] = "PENALIZADO"
            dados["pontos"] = max(0, dados["pontos"] - 0.2)

    else:
        if dados["tempo_zona"] > 0:
            dados["tempo_fora_zona"] += delta_tempo

            # Caso 1: saiu antes da penalidade
            if dados["estado_jogador"] == "NORMAL" and dados["tempo_fora_zona"] >= 1:
                dados["tempo_zona"] = 0
                dados["tempo_fora_zona"] = 0

            # Caso 2: estava penalizado → reativação correta
            elif dados["estado_jogador"] == "PENALIZADO" and dados["tempo_fora_zona"] >= 3:
                dados["estado_jogador"] = "NORMAL"
                dados["tempo_zona"] = 0
                dados["tempo_fora_zona"] = 0

def desenhar_jogador(tela, dados, agora):
    cor_jogador = BRANCO
    if dados["estado_jogador"] != "NORMAL" and (int(agora * 10) % 2 == 0): cor_jogador = AMARELO
    if dados["escudo"] > 0:
        pygame.draw.circle(tela, LARANJA, (int(dados["nave_x"]), int(dados["nave_y"])), 32, 2)

    if dados["tiros"] > 0:
        aura_cor = ROSA if dados["plasma_tiros"] > 0 else CIANO
        pygame.draw.circle(tela, aura_cor, (int(dados["nave_x"]), int(dados["nave_y"])), 28, 2)

    desenhar_triangulo(
        tela,
        cor_jogador,
        (dados["nave_x"], dados["nave_y"]),
        14,
        "CIMA"
    )