import random

import pygame

from config import BRANCO, CIANO, ROSA
from inimigos import criar_asteroide

def soltar_itens_nave_mae(dados):      # linhas 454 a 468
    dados["nave_mae"]["nucleo_quebrado"] = True
    num_powerups = random.randint(3, 6)
    espacamento = 35
    inicio_x = dados["nave_mae"]["x"] + 50 - (num_powerups * espacamento) // 2
    for i in range(num_powerups):
        tipo = random.choice(["VIDA", "TIRO", "ESCUDO", "PONTOS"])
        dados["itens"].append({
            "x": inicio_x + (i * espacamento) + random.randint(-5, 5),
            "y": dados["nave_mae"]["y"] + 50 + random.randint(-10, 10),
            "vel": 4, "tipo": tipo
        })
    dados["mensagem_texto"] = "NÚCLEO DA NAVE-MÃE DESTRUÍDO!"
    dados["mensagem_cor"] = BRANCO
    dados["mensagem_tempo"] = 2

def atualizar_lasers(dados):          # devolve True se o Boss foi destruído
    nave_mae_destruida = False
    for l in dados["lasers"][:]:
        l["y"] -= l["vel"]
        rl = pygame.Rect(l["x"] - 2, l["y"], 4, 15)
        hit = False

        # 1. Colisão com o Boss
        if dados["nave_mae"]["ativo"] and rl.colliderect(
                pygame.Rect(dados["nave_mae"]["x"], dados["nave_mae"]["y"], 100, 100)):
            dano = 3 if l.get("plasma", False) else 1
            dados["nave_mae"]["vida"] -= dano

            if dados["nave_mae"]["vida"] <= dados["nave_mae"]["maximo_vidas"] / 2 and not dados["nave_mae"]["nucleo_quebrado"]:
                soltar_itens_nave_mae(dados)

            dados["pontos"] += 2
            hit = True
            for _ in range(3):
                dados["particulas"].append(
                    {"x": l["x"], "y": l["y"], "vx": random.uniform(-2, 2), "vy": random.uniform(-2, 2),
                     "t": 30})

            if dados["nave_mae"]["vida"] <= 0:
                nave_mae_destruida = True

        # 2. Colisão com Naves Roxas (Sentinelas)
        if not hit:
            for r in dados["sentinelas"][:]:
                if rl.colliderect(pygame.Rect(r["x"] - 12, r["y"] - 12, 24, 24)):
                    if l.get("plasma", False):
                        dados["sentinelas"].remove(r)
                        dados["pontos"] += 50
                        hit = True
                    else:
                        hit = True  # Laser comum não mata, mas some
                    break

        # 3. Colisão com Naves Azuis
        if not hit:
            for n in dados["patrulheiros"][:]:
                if rl.colliderect(pygame.Rect(n["x"] - 15, n["y"] - 15, 30, 30)):
                    dados["patrulheiros"].remove(n)
                    dados["pontos"] += 40 if l.get("plasma", False) else 20
                    hit = True
                    break

        # 4. Colisão com Asteroides
        if not hit and not dados["nave_mae"]["ativo"]:
            for ast in dados["asteroides"]:
                if rl.colliderect(pygame.Rect(ast["x"], ast["y"], ast["tam"], ast["tam"])):
                    ast.update(criar_asteroide(dados["nivel"]))
                    dados["pontos"] += 10 if l.get("plasma", False) else 5
                    hit = True
                    break

        # Remove o laser se ele bater em algo ou sair da tela
        if l["y"] < -20 or hit:
            if l in dados["lasers"]:
                dados["lasers"].remove(l)

            return nave_mae_destruida

def desenhar_lasers(tela, dados):
    for l in dados["lasers"]:
        cor_laser = ROSA if l.get("plasma", False) else CIANO
        pygame.draw.rect(tela, cor_laser, (l["x"] - 2, l["y"], 4, 15))
