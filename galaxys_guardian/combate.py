import random

import pygame

from config import BRANCO, CIANO, ROSA
from inimigos import criar_asteroide

def soltar_itens_nave_mae(dados):      # linhas 454 a 468
    dados["nave_mae"]["nucleo_quebrado"] = True
    numero_itens = random.randint(3, 6)
    espacamento = 35
    inicio_x = dados["nave_mae"]["x"] + 50 - (numero_itens * espacamento) // 2
    for i in range(numero_itens):
        tipo_itens = random.choice(["VIDA", "TIRO", "ESCUDO", "PONTOS"])
        dados["itens"].append({
            "x": inicio_x + (i * espacamento) + random.randint(-5, 5),
            "y": dados["nave_mae"]["y"] + 50 + random.randint(-10, 10),
            "velocidade": 4, "tipo_item": tipo_itens
        })
    dados["mensagem_texto"] = "NÚCLEO DA NAVE-MÃE DESTRUÍDO!"
    dados["mensagem_cor"] = BRANCO
    dados["mensagem_tempo"] = 2

def atualizar_lasers(dados):          # devolve True se o Boss foi destruído
    nave_mae_destruida = False
    for laser in dados["lasers"][:]:
        laser["y"] -= laser["velocidade"]
        retangulo_laser = pygame.Rect(laser["x"] - 2, laser["y"], 4, 15)
        acertou = False

        # 1. Colisão com o Boss
        if dados["nave_mae"]["ativo"] and retangulo_laser.colliderect(
                pygame.Rect(dados["nave_mae"]["x"], dados["nave_mae"]["y"], 100, 100)):
            dano = 3 if laser.get("plasma", False) else 1
            dados["nave_mae"]["vida"] -= dano

            if dados["nave_mae"]["vida"] <= dados["nave_mae"]["maximo_vidas"] / 2 and not dados["nave_mae"]["nucleo_quebrado"]:
                soltar_itens_nave_mae(dados)

            dados["pontos"] += 2
            acertou = True
            for _ in range(3):
                dados["particulas"].append(
                    {"x": laser["x"], "y": laser["y"], "velocidade_x": random.uniform(-2, 2), "velocidade_y": random.uniform(-2, 2),
                     "tempo_vida": 30})

            if dados["nave_mae"]["vida"] <= 0:
                nave_mae_destruida = True

        # 2. Colisão com Naves Roxas (Sentinelas)
        if not acertou:
            for sentinela in dados["sentinelas"][:]:
                if retangulo_laser.colliderect(pygame.Rect(sentinela["x"] - 12, sentinela["y"] - 12, 24, 24)):
                    if laser.get("plasma", False):
                        dados["sentinelas"].remove(sentinela)
                        dados["pontos"] += 50
                        acertou = True
                    else:
                        acertou = True  # Laser comum não mata, mas some
                    break

        # 3. Colisão com Naves Azuis
        if not acertou:
            for patrulheiros in dados["patrulheiros"][:]:
                if retangulo_laser.colliderect(pygame.Rect(patrulheiros["x"] - 15, patrulheiros["y"] - 15, 30, 30)):
                    dados["patrulheiros"].remove(patrulheiros)
                    dados["pontos"] += 40 if laser.get("plasma", False) else 20
                    acertou = True
                    break

        # 4. Colisão com Asteroides
        if not acertou and not dados["nave_mae"]["ativo"]:
            for asteroide in dados["asteroides"]:
                if retangulo_laser.colliderect(pygame.Rect(asteroide["x"], asteroide["y"], asteroide["tamanho"], asteroide["tamanho"])):
                    asteroide.update(criar_asteroide(dados["fase"]))
                    dados["pontos"] += 10 if laser.get("plasma", False) else 5
                    acertou = True
                    break

        # Remove o laser se ele bater em algo ou sair da tela
        if laser["y"] < -20 or acertou:
            if laser in dados["lasers"]:
                dados["lasers"].remove(laser)

            return nave_mae_destruida

def desenhar_lasers(tela, dados):
    for laser in dados["lasers"]:
        cor_laser = ROSA if laser.get("plasma", False) else CIANO
        pygame.draw.rect(tela, cor_laser, (laser["x"] - 2, laser["y"], 4, 15))
