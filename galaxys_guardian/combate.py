import pygame
import random
from config import PRETO, BRANCO, VERMELHO, AZUL, AMARELO, VERDE, CIANO, ROXO, LARANJA, ROSA
from inimigos import criar_asteroide, criar_nave_roxa, criar_nave_inimiga

def soltar_itens_do_boss(dados):      # linhas 454 a 468
    dados["boss"]["nucleo_quebrado"] = True
    num_powerups = random.randint(3, 6)
    espacamento = 35
    inicio_x = dados["boss"]["x"] + 50 - (num_powerups * espacamento) // 2
    for i in range(num_powerups):
        tipo = random.choice(["VIDA", "TIRO", "ESCUDO", "PONTOS"])
        dados["lista_itens"].append({
            "x": inicio_x + (i * espacamento) + random.randint(-5, 5),
            "y": dados["boss"]["y"] + 50 + random.randint(-10, 10),
            "vel": 4, "tipo": tipo
        })
    dados["msg_texto"] = "NÚCLEO DA NAVE-MÃE DESTRUÍDO!"
    dados["msg_cor"] = BRANCO
    dados["msg_timer"] = 2

def atualizar_lasers(dados):          # devolve True se o Boss foi destruído
    boss_destruido = False
    for l in dados["lista_lasers"][:]:
        l["y"] -= l["vel"]
        rl = pygame.Rect(l["x"] - 2, l["y"], 4, 15)
        hit = False

        # 1. Colisão com o Boss
        if dados["boss"]["ativo"] and rl.colliderect(
                pygame.Rect(dados["boss"]["x"], dados["boss"]["y"], 100, 100)):
            dano = 3 if l.get("plasma", False) else 1
            dados["boss"]["vida"] -= dano

            if dados["boss"]["vida"] <= dados["boss"]["vida_max"] / 2 and not dados["boss"]["nucleo_quebrado"]:
                soltar_itens_do_boss(dados)

            dados["pontos"] += 2
            hit = True
            for _ in range(3):
                dados["particulas"].append(
                    {"x": l["x"], "y": l["y"], "vx": random.uniform(-2, 2), "vy": random.uniform(-2, 2),
                     "t": 30})

            if dados["boss"]["vida"] <= 0:
                boss_destruido = True

        # 2. Colisão com Naves Roxas (Sentinelas)
        if not hit:
            for r in dados["lista_nav_roxas"][:]:
                if rl.colliderect(pygame.Rect(r["x"] - 12, r["y"] - 12, 24, 24)):
                    if l.get("plasma", False):
                        dados["lista_nav_roxas"].remove(r)
                        dados["pontos"] += 50
                        hit = True
                    else:
                        hit = True  # Laser comum não mata, mas some
                    break

        # 3. Colisão com Naves Azuis
        if not hit:
            for n in dados["lista_nav"][:]:
                if rl.colliderect(pygame.Rect(n["x"] - 15, n["y"] - 15, 30, 30)):
                    dados["lista_nav"].remove(n)
                    dados["pontos"] += 40 if l.get("plasma", False) else 20
                    hit = True
                    break

        # 4. Colisão com Asteroides
        if not hit and not dados["boss"]["ativo"]:
            for ast in dados["lista_ast"]:
                if rl.colliderect(pygame.Rect(ast["x"], ast["y"], ast["tam"], ast["tam"])):
                    ast.update(criar_asteroide(dados["nivel"]))
                    dados["pontos"] += 10 if l.get("plasma", False) else 5
                    hit = True
                    break

        # Remove o laser se ele bater em algo ou sair da tela
        if l["y"] < -20 or hit:
            if l in dados["lista_lasers"]:
                dados["lista_lasers"].remove(l)

            return boss_destruido

def desenhar_lasers(tela, dados):
    for l in dados["lista_lasers"]:
        cor_laser = ROSA if l.get("plasma", False) else CIANO
        pygame.draw.rect(tela, cor_laser, (l["x"] - 2, l["y"], 4, 15))
