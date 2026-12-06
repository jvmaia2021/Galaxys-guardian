import pygame
import random
import time
import math
from config import LARGURA, ALTURA
from config import PRETO, BRANCO, VERMELHO, AZUL, AMARELO, VERDE, CIANO, ROXO, LARANJA, ROSA
from efeitos import desenhar_triangulo
from jogador import levar_dano

def criar_asteroide(nivel=1):
    vel_ajustada = 4 + (nivel * 0.8)
    variacao = random.randint(0, 7)
    tamanho = 30 + variacao
    return {"x": random.randint(0, LARGURA - tamanho), "y": random.randint(-600, -50),
            "vel": random.uniform(vel_ajustada, vel_ajustada + 2), "tam": tamanho}


def criar_nave_inimiga(nivel=1):
    direcao = random.choice([1, -1])
    x_inicial = -100 if direcao == 1 else LARGURA + 100
    return {"x": x_inicial, "y": random.randint(50, ALTURA - 220), "vel_x": (5 + (nivel * 0.6)) * direcao,
            "direcao": direcao}


def criar_nave_roxa(nivel=1):
    # Velocidade base de 2, mas aumenta 0.15 por nível (sempre mais lento que outros inimigos)
    vel_base = 2 + (nivel * 0.17)
    return {
        "x": random.randint(50, LARGURA - 50),
        "y": -40,
        "vel_y": vel_base,
        "vel_x": 0
    }

def atualizar_asteroides(dados, rect_p):
    if not dados["boss"]["ativo"]:
        for ast in dados["lista_ast"]:
            ast["y"] += ast["vel"]
            if ast["y"] > ALTURA: ast.update(criar_asteroide(dados["nivel"])); dados["pontos"] += 1
            if rect_p.colliderect(pygame.Rect(ast["x"], ast["y"], ast["tam"], ast["tam"])):
                levar_dano(dados)
                ast.update(criar_asteroide(dados["nivel"]))

def atualizar_naves_azuis(dados, rect_p):
    if dados["nivel"] >= 2 and not dados["boss"]["ativo"] and len(dados["lista_nav"]) < 3:
        if random.random() < 0.01: dados["lista_nav"].append(criar_nave_inimiga(dados["nivel"]))

    for n in dados["lista_nav"][:]:
        n["x"] += n["vel_x"]
        diff_y = dados["nave_y"] - n["y"]
        if abs(diff_y) > 5: n["y"] += (1.5 + (dados["nivel"] * 0.2)) if diff_y > 0 else -(
                1.5 + (dados["nivel"] * 0.2))
        if rect_p.colliderect(pygame.Rect(n["x"] - 15, n["y"] - 15, 30, 30)):
            levar_dano(dados)
            dados["lista_nav"].remove(n)
        elif n["x"] > LARGURA + 150 or n["x"] < -150:
            dados["lista_nav"].remove(n)

def atualizar_naves_roxas(dados, rect_p):
    for r in dados["lista_nav_roxas"][:]:
        dx = 0
        dy = r["vel_y"]

        # Movimento descendente
        r["y"] += dy

        # Perseguição horizontal suave
        diff_x = dados["nave_x"] - r["x"]
        if abs(diff_x) > 5:
            dx = 1 if diff_x > 0 else -1
            r["x"] += dx

        # Guarda a direção para o desenho
        r["dx"] = dx
        r["dy"] = dy

        # Colisão com o jogador
        if rect_p.colliderect(pygame.Rect(r["x"] - 12, r["y"] - 12, 24, 24)):
            dados["tiros"] = max(0, dados["tiros"] - 15)
            dados["lista_nav_roxas"].remove(r)

        # Saiu da tela
        elif r["y"] > ALTURA + 40:
            dados["lista_nav_roxas"].remove(r)

def atualizar_boss(dados, dt, rect_p):
    if dados["boss"]["ativo"]:
        if dados["boss"]["y"] < 60:
            dados["boss"]["y"] += 1
        else:
            dados["boss"]["x"] += dados["boss"]["vel_x"]
            if dados["boss"]["x"] <= 0 or dados["boss"]["x"] >= LARGURA - 100:
                dados["boss"]["vel_x"] *= -1

            # Regeneração única do boss
            if (0 < dados["boss"]["vida"] <= 15 and
                    not dados["boss"]["regen"]):

                dados["boss"]["regen"] = True

                if random.random() < 0.3:
                    regen = random.randint(10, 30)
                    dados["boss"]["vida"] = min(dados["boss"]["vida_max"], dados["boss"]["vida"] + regen)
                    dados["boss"]["pulsando"] = True
                    dados["boss"]["pulso_timer"] = 2.0

                    dados["msg_texto"] = "A Nave-mãe parece estar se recuperando..."
                    dados["msg_cor"] = VERDE
                    dados["msg_timer"] = 2.5

            # Atualizar pulso
            if dados["boss"]["pulsando"]:
                dados["boss"]["pulso_timer"] -= dt
                if dados["boss"]["pulso_timer"] <= 0:
                    dados["boss"]["pulsando"] = False

        for atk in dados["lista_atk_boss"][:]:
            atk["y"] += atk["vel_y"];
            atk["x"] += atk["vel_x"]
            if rect_p.colliderect(pygame.Rect(atk["x"], atk["y"], 15, 15)):
                levar_dano(dados)
                dados["lista_atk_boss"].remove(atk)
            elif atk["y"] > ALTURA:
                dados["lista_atk_boss"].remove(atk)

def boss_atacar(dados):             # o disparo dos 5 tiros do timer
    for i in range(-2, 3):
        dados["lista_atk_boss"].append(
            {"x": dados["boss"]["x"] + 50, "y": dados["boss"]["y"] + 100, "vel_y": 7, "vel_x": i * 2})

def desenhar_inimigos(tela, dados):  # asteroides, azuis e roxas
    for ast in dados["lista_ast"]:
        pygame.draw.rect(tela, VERMELHO, (ast["x"], ast["y"], ast["tam"], ast["tam"]))
        pygame.draw.rect(tela, BRANCO, (ast["x"], ast["y"], ast["tam"], ast["tam"]), 1)
    for n in dados["lista_nav"]:
        desenhar_triangulo(tela, AZUL, (n["x"], n["y"]), 15, "DIREITA" if n["direcao"] == 1 else "ESQUERDA")
    for r in dados["lista_nav_roxas"]:
        # Decide a direção visual com base no movimento
        if abs(r.get("dx", 0)) > abs(r.get("dy", 1)):
            direcao = "DIREITA" if r.get("dx", 0) > 0 else "ESQUERDA"
        else:
            direcao = "CIMA"
        desenhar_triangulo(
            tela,
            ROXO,
            (int(r["x"]), int(r["y"])),
            12,
            direcao
        )

def desenhar_boss(tela, dados,estado_jogo):      # nave, barra de vida e ataques
    # Boss (visível em PLAYING e WIN_DELAY)
    if dados["boss"]["ativo"] and (estado_jogo == 'PLAYING' or estado_jogo == 'WIN_DELAY'):
        # Efeito de pulso (regeneração)
        alpha_boss = 255
        if dados["boss"]["pulsando"]:
            alpha_boss = int(200 + 55 * math.sin(time.time() * 8))

        boss_surface = pygame.Surface((100, 100))
        boss_surface.set_alpha(alpha_boss)
        boss_surface.fill(ROXO)
        tela.blit(boss_surface, (dados["boss"]["x"], dados["boss"]["y"]))

        if not dados["boss"]["nucleo_quebrado"]:
            pygame.draw.rect(
                tela,
                BRANCO,
                (dados["boss"]["x"] + 20, dados["boss"]["y"] + 20, 60, 60),
                3
            )
        barra_x = LARGURA // 2 - 100
        barra_y = 10
        largura_total = 200

        # Vida perdida (fundo vermelho)
        pygame.draw.rect(tela, VERMELHO, (barra_x, barra_y, largura_total, 8))

        # Vida restante (verde)
        pygame.draw.rect(
            tela,
            VERDE,
            (barra_x, barra_y, largura_total * (dados["boss"]["vida"] / dados["boss"]["vida_max"]), 8)
        )
        for a in dados["lista_atk_boss"]: pygame.draw.circle(tela, VERMELHO, (int(a["x"]), int(a["y"])), 7)