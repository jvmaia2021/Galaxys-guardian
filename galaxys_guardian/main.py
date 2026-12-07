import pygame
import sys
from itens import criar_item, atualizar_itens, desenhar_itens
from jogador import levar_dano, mover_jogador, atirar, atualizar_zona, desenhar_jogador
from inimigos import *
from combate import atualizar_lasers, desenhar_lasers
from telas import *

# --- Configurações Iniciais ---
pygame.init()
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption(f"Galaxy's Guardian: versão " + VERSAO)

def reset_jogo():
    return {
        "nave_x": LARGURA // 2, "nave_y": ALTURA // 2,
        "vidas": 5, "pontos": 0, "nivel": 1, "tiros": 10, "escudo": 1,
        "vidas_max": 5,
        "boss": {
            "x": LARGURA // 2 - 50,
            "y": -150,
            "vida": 100,
            "vida_max": 100,
            "ativo": False,
            "vel_x": 5,
            "derrotado": False,
            "nucleo_quebrado": False,
            "pulsando": False,
            "pulso_timer": 0,
            "regen": False
        },
        "lista_ast": [criar_asteroide(1) for _ in range(4)],
        "lista_nav": [], "lista_itens": [], "lista_lasers": [], "lista_atk_boss": [], "particulas": [],
        "zona_timer": 0,
        "fora_zona_timer": 0,
        "estado": "NORMAL",
        "zona_y_limite": ALTURA - 80,
        "lista_nav_roxas": [],
        "plasma_tiros": 0,
        "msg_timer": 0,
        "msg_texto": "",
        "msg_cor": ROSA,

    }

dados = reset_jogo()
dados["fim_timer"] = 0
lista_estrelas = [{"x": random.randint(0, LARGURA), "y": random.randint(0, ALTURA), "vel": random.randint(1, 3)} for _
                  in range(50)]
relogio = pygame.time.Clock()
estado_jogo = 'START'

TIMER_ITEM = pygame.USEREVENT + 1
pygame.time.set_timer(TIMER_ITEM, 10000)
TIMER_ATAQUE_BOSS = pygame.USEREVENT + 2

# --- LOOP PRINCIPAL ---
while True:
    agora = time.time()
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if estado_jogo in ['PLAYING', 'WIN_DELAY', 'GAMEOVER_DELAY']:


            if evento.type == TIMER_ITEM and estado_jogo == 'PLAYING':
                # Passamos o dicionário completo e a verificação de emergência
                novo_item = criar_item(dados, emergencia_vida=(dados["vidas"] <= 2))
                dados["lista_itens"].append(novo_item)

            if evento.type == TIMER_ATAQUE_BOSS and dados["boss"]["ativo"] and estado_jogo == 'PLAYING':
                boss_atacar(dados)

            if evento.type == pygame.KEYDOWN and estado_jogo == 'PLAYING':
                atirar(dados, evento)

        elif evento.type == pygame.KEYDOWN:
            if estado_jogo == 'START' and evento.key == pygame.K_SPACE:
                tela_loading(tela);
                dados = reset_jogo();
                estado_jogo = 'PLAYING'
            elif estado_jogo in ['GAMEOVER', 'WIN'] and evento.type == pygame.KEYDOWN:
                estado_jogo = 'START'

    if estado_jogo in ['PLAYING', 'WIN_DELAY', 'GAMEOVER_DELAY']:
        # desenha tudo normalmente
        # --- LÓGICA DE MOVIMENTO E JOGO ---
        mover_jogador(dados, estado_jogo)

        # Lógica da Zona de Conforto
        dt = relogio.get_time() / 1000

        atualizar_zona(dados, dt)

        # Progressão por Pontos
        if dados["nivel"] < 10 and dados["pontos"] >= dados["nivel"] * 50:
            dados["nivel"] += 1
            if dados["nivel"] == 10:
                dados["boss"]["ativo"] = True
                pygame.time.set_timer(TIMER_ATAQUE_BOSS, 1000)
                dados["lista_ast"].clear()  # Asteroides param no Boss

        rect_p = pygame.Rect(dados["nave_x"] - 12, dados["nave_y"] - 12, 24, 24)

        # Asteroides (Só aparecem antes do Boss)
        atualizar_asteroides(dados, rect_p)

        # Naves Azuis (Com IA de perseguição original)
        atualizar_naves_azuis(dados, rect_p)

        # Naves Roxas
        atualizar_naves_roxas(dados, rect_p)

        if estado_jogo == 'PLAYING':
            # Naves Roxas (Raras, inclusive no Boss)
            chance_roxa = 0.001 if dados["boss"]["ativo"] else 0.0005
            if random.random() < chance_roxa:
                dados["lista_nav_roxas"].append(criar_nave_roxa(dados["nivel"]))
                dados["msg_texto"] = "CUIDADO: SENTINELA DETECTADA!"
                dados["msg_cor"] = ROXO
                dados["msg_timer"] = 2

        # Boss e Partículas
        atualizar_boss(dados, dt, rect_p)

        # --- LASERS E COLISÕES (SUBSTITUIR AQUI) ---
        if atualizar_lasers(dados) and estado_jogo == 'PLAYING':
            estado_jogo = 'WIN_DELAY'
            pygame.time.set_timer(TIMER_ATAQUE_BOSS, 0)

            dados["fim_timer"] = 2.5
            dados["particulas"].clear()
            for _ in range(70):
                dados["particulas"].append({"x": dados["boss"]["x"] + 50, "y": dados["boss"]["y"] + 50,
                                            "vx": random.uniform(-3, 3), "vy": random.uniform(-3, 3),
                                            "t": random.randint(30, 60), "cor": ROXO})

        # Itens
        atualizar_itens(dados, rect_p)

        for p in dados["particulas"][:]:
            p["x"] += p["vx"];
            p["y"] += p["vy"];
            p["t"] -= 1

            pygame.draw.circle(tela, p.get("cor", BRANCO), (int(p["x"]), int(p["y"])), 2)

            if p["t"] <= 0:
                dados["particulas"].remove(p)

        if dados["vidas"] <= 0 and estado_jogo == 'PLAYING':
            estado_jogo = 'GAMEOVER_DELAY'
            pygame.time.set_timer(TIMER_ATAQUE_BOSS, 0)
            dados["fim_timer"] = 2.0

            dados["particulas"].clear()
            for _ in range(50):
                dados["particulas"].append({
                    "x": dados["nave_x"],
                    "y": dados["nave_y"],
                    "vx": random.uniform(-4, 4),
                    "vy": random.uniform(-4, 4),
                    "t": random.randint(30, 50),
                    "cor": BRANCO
                })

    # --- DESENHO ---
    tela.fill(PRETO)

    # 1. Estrelas (Fundo)
    for e in lista_estrelas:
        e["y"] += e["vel"]
        if e["y"] > ALTURA: e["y"] = 0
        pygame.draw.circle(tela, BRANCO, (e["x"], e["y"]), 1)

    # 2. SISTEMA DE PARTÍCULAS (Mova para cá para aparecerem no Delay!)
    for p in dados["particulas"][:]:
        p["x"] += p.get("vx", 0)
        p["y"] += p.get("vy", 0)
        p["t"] -= 1
        pygame.draw.circle(tela, p.get("cor", BRANCO), (int(p["x"]), int(p["y"])), 2)
        if p["t"] <= 0:
            dados["particulas"].remove(p)

    # 3. LÓGICA DO DELAY (CORRIGIDA)
    if estado_jogo in ['WIN_DELAY', 'GAMEOVER_DELAY']:
        dt = relogio.get_time() / 1000
        dados["fim_timer"] -= dt  # SUBTRAI APENAS UMA VEZ!

        if estado_jogo == 'GAMEOVER_DELAY':
            # Cria partículas brancas na nave
            for _ in range(3):
                dados["particulas"].append({
                    "x": dados["nave_x"], "y": dados["nave_y"],
                    "vx": random.uniform(-3, 3), "vy": random.uniform(-3, 3),
                    "t": 30, "cor": BRANCO
                })
            # Desenha a nave parada explodindo
            desenhar_triangulo(tela, BRANCO, (dados["nave_x"], dados["nave_y"]), 14, "CIMA")

        elif estado_jogo == 'WIN_DELAY':
            # Cria partículas roxas no Boss
            for _ in range(3):
                dados["particulas"].append({
                    "x": dados["boss"]["x"] + 50, "y": dados["boss"]["y"] + 50,
                    "vx": random.uniform(-5, 5), "vy": random.uniform(-5, 5),
                    "t": 40, "cor": ROXO
                })
            # Desenha o Boss parado explodindo
            pygame.draw.rect(tela, ROXO, (dados["boss"]["x"], dados["boss"]["y"], 100, 100))

        # Muda de estado apenas quando o timer realmente zerar
        if dados["fim_timer"] <= 0:
            estado_jogo = 'WIN' if estado_jogo == 'WIN_DELAY' else 'GAMEOVER'

    if estado_jogo == 'PLAYING':
        # UI Prioritária
        desenhar_avisos(tela, dados, dt)

        # Jogador (Triângulo Centralizado + Auras)
        # Jogador (visível em PLAYING e GAMEOVER_DELAY)
        if estado_jogo == 'PLAYING' or estado_jogo == 'GAMEOVER_DELAY':
            desenhar_jogador(tela, dados, agora)

        # Inimigos e Itens

        desenhar_inimigos(tela, dados)

        desenhar_itens(dados, tela)

        for p in dados["particulas"]: pygame.draw.circle(tela, ROXO, (int(p["x"]), int(p["y"])), 3)

        desenhar_boss(tela, dados, estado_jogo)

        desenhar_lasers(tela, dados)

        # HUD
        desenhar_hud(tela, dados)

    elif estado_jogo == 'START':
        desenhar_inicio(tela)

    elif estado_jogo == 'WIN':
        desenhar_vitoria(tela, dados)

    elif estado_jogo == 'GAMEOVER':
        desenhar_derrota(tela, dados)

        # Atualiza e desenha TODAS as partículas ativas no sistema
        for p in dados["particulas"][:]:
            p["x"] += p.get("vx", 0)
            p["y"] += p.get("vy", 0)
            p["t"] -= 1
            # Pega a cor da partícula ou usa BRANCO como padrão
            cor_p = p.get("cor", BRANCO)
            pygame.draw.circle(tela, cor_p, (int(p["x"]), int(p["y"])), 2)

            if p["t"] <= 0:
                dados["particulas"].remove(p)

    pygame.display.flip()
    relogio.tick(60)
