import random
import time
import sys

import pygame

from itens import criar_item, atualizar_itens, desenhar_itens
from jogador import mover_jogador, atirar, atualizar_zona, desenhar_jogador
from inimigos import criar_asteroide, criar_sentinela
from inimigos import atualizar_nave_mae, atualizar_asteroides, atualizar_sentinela, atualizar_patrulheiro
from inimigos import desenhar_inimigos, desenhar_nave_mae
from inimigos import disparar_ataque_nave_mae
from combate import atualizar_lasers, desenhar_lasers
from telas import mostrar_carregamento
from telas import desenhar_painel, desenhar_avisos, desenhar_vitoria, desenhar_derrota,desenhar_inicio
from config import LARGURA, ALTURA, TITULO
from config import ROSA, ROXO, PRETO, BRANCO
from efeitos import desenhar_triangulo

# --- Configurações Iniciais ---
pygame.init()
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption(f"{TITULO}")

def reiniciar_jogo():
    return {
        "nave_x": LARGURA // 2, "nave_y": ALTURA // 2,
        "vidas": 5, "pontos": 0, "fase": 0, "tiros": 10, "escudo": 5,
        "maximo_vidas": 5,
        "nave_mae": {
            "x": LARGURA // 2 - 50,
            "y": -150,
            "vida": 100,
            "maximo_vidas": 100,
            "ativo": False,
            "velocidade_x_nave_mae": 5,
            "derrotado": False,
            "nucleo_quebrado": False,
            "pulsando": False,
            "pulso_tempo": 0,
            "regeneracao": False
        },
        "asteroides": [criar_asteroide(1) for _ in range(4)],
        "patrulheiros": [], "itens": [], "lasers": [], "ataques_nave_mae": [], "particulas": [], "sentinelas": [],
        "tempo_zona": 0,
        "tempo_fora_zona": 0,
        "estado_jogador": "NORMAL",
        "zona_y_limite": ALTURA - 80,
        "plasma_tiros": 0,
        "mensagem_tempo": 0,
        "mensagem_texto": "",
        "mensagem_cor": ROSA,

    }

dados = reiniciar_jogo()
dados["fim_tempo"] = 0
estrelas = [{"x": random.randint(0, LARGURA), "y": random.randint(0, ALTURA), "velocidade": random.randint(1, 3)} for _ in range(50)]
relogio = pygame.time.Clock()
estado_jogo = 'INICIO'

TEMPO_ITEM = pygame.USEREVENT + 1
pygame.time.set_timer(TEMPO_ITEM, 10000)
TEMPO_ATAQUE_NAVE_MAE = pygame.USEREVENT + 2

# --- LOOP PRINCIPAL ---
while True:
    agora = time.time()
    delta_tempo = relogio.get_time() / 1000
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if estado_jogo == 'JOGANDO':


            if evento.type == TEMPO_ITEM:
                # Passamos o dicionário completo e a verificação de emergência
                novo_item = criar_item(dados, emergencia_vida=(dados["vidas"] <= 2))
                dados["itens"].append(novo_item)

            if evento.type == TEMPO_ATAQUE_NAVE_MAE and dados["nave_mae"]["ativo"]:
                disparar_ataque_nave_mae(dados)

            if evento.type == pygame.KEYDOWN:
                atirar(dados, evento)

        elif evento.type == pygame.KEYDOWN:
            if estado_jogo == 'INICIO' and evento.key == pygame.K_SPACE:
                mostrar_carregamento(tela)
                dados = reiniciar_jogo()
                estado_jogo = 'JOGANDO'
            elif estado_jogo in ['DERROTA', 'VITORIA']:
                estado_jogo = 'INICIO'

    if estado_jogo in ['JOGANDO', 'VITORIA_ESPERA', 'DERROTA_ESPERA']:
        # desenha tudo normalmente
        # --- LÓGICA DE MOVIMENTO E JOGO ---
        mover_jogador(dados, estado_jogo)

        # Lógica da Zona de Conforto
        atualizar_zona(dados, delta_tempo)

        # Progressão por Pontos
        if dados["fase"] < 10 and dados["pontos"] >= dados["fase"] * 50:
            dados["fase"] += 1
            if dados["fase"] == 10:
                dados["nave_mae"]["ativo"] = True
                pygame.time.set_timer(TEMPO_ATAQUE_NAVE_MAE, 1000)
                dados["asteroides"].clear()  # Asteroides param no Boss

        triangulo_jogador = pygame.Rect(dados["nave_x"] - 12, dados["nave_y"] - 12, 24, 24)

        # Asteroides (Só aparecem antes do Boss)
        atualizar_asteroides(dados, triangulo_jogador)

        # Naves Azuis (Com IA de perseguição original)
        atualizar_patrulheiro(dados, triangulo_jogador)

        # Naves Roxas
        atualizar_sentinela(dados, triangulo_jogador)

        if estado_jogo == 'JOGANDO':
            # Naves Roxas (Raras, inclusive no Boss)
            chance_sentinela = 0.001 if dados["nave_mae"]["ativo"] else 0.0005
            if random.random() < chance_sentinela:
                dados["sentinelas"].append(criar_sentinela(dados["fase"]))
                dados["mensagem_texto"] = "CUIDADO: SENTINELA DETECTADA!"
                dados["mensagem_cor"] = ROXO
                dados["mensagem_tempo"] = 2

        # Boss e Partículas
        atualizar_nave_mae(dados, delta_tempo, triangulo_jogador)

        # --- LASERS E COLISÕES (SUBSTITUIR AQUI) ---
        if atualizar_lasers(dados) and estado_jogo == 'JOGANDO':
            estado_jogo = 'VITORIA_ESPERA'
            pygame.time.set_timer(TEMPO_ATAQUE_NAVE_MAE, 0)

            dados["fim_tempo"] = 2.5
            dados["particulas"].clear()
            for _ in range(70):
                dados["particulas"].append({"x": dados["nave_mae"]["x"] + 50, "y": dados["nave_mae"]["y"] + 50,
                                            "velocidade_x": random.uniform(-3, 3), "velocidade_y": random.uniform(-3, 3),
                                            "tempo_vida": random.randint(30, 60), "cor": ROXO})

        # Itens
        atualizar_itens(dados, triangulo_jogador)


        if dados["vidas"] <= 0 and estado_jogo == 'JOGANDO':
            estado_jogo = 'DERROTA_ESPERA'
            pygame.time.set_timer(TEMPO_ATAQUE_NAVE_MAE, 0)
            dados["fim_tempo"] = 2.0

            dados["particulas"].clear()
            for _ in range(50):
                dados["particulas"].append({
                    "x": dados["nave_x"],
                    "y": dados["nave_y"],
                    "velocidade_x": random.uniform(-4, 4),
                    "velocidade_y": random.uniform(-4, 4),
                    "tempo_vida": random.randint(30, 50),
                    "cor": BRANCO
                })

    # --- DESENHO ---
    tela.fill(PRETO)

    # 1. Estrelas (Fundo)
    for estrela in estrelas:
        estrela["y"] += estrela["velocidade"]
        if estrela["y"] > ALTURA: estrela["y"] = 0
        pygame.draw.circle(tela, BRANCO, (estrela["x"], estrela["y"]), 1)

    # 2. SISTEMA DE PARTÍCULAS (Mova para cá para aparecerem no Delay!)
    for particula in dados["particulas"][:]:
        particula["x"] += particula.get("velocidade_x", 0)
        particula["y"] += particula.get("velocidade_y", 0)
        particula["tempo_vida"] -= 1
        pygame.draw.circle(tela, particula.get("cor", BRANCO), (int(particula["x"]), int(particula["y"])), 2)
        if particula["tempo_vida"] <= 0:
            dados["particulas"].remove(particula)

    # 3. LÓGICA DO DELAY (CORRIGIDA)
    if estado_jogo in ['VITORIA_ESPERA', 'DERROTA_ESPERA']:
        dados["fim_tempo"] -= delta_tempo  # SUBTRAI APENAS UMA VEZ!

        if estado_jogo == 'DERROTA_ESPERA':
            # Cria partículas brancas na nave
            for _ in range(3):
                dados["particulas"].append({
                    "x": dados["nave_x"], "y": dados["nave_y"],
                    "velocidade_x": random.uniform(-3, 3), "velocidade_y": random.uniform(-3, 3),
                    "tempo_vida": 30, "cor": BRANCO
                })
            # Desenha a nave parada explodindo
            desenhar_triangulo(tela, BRANCO, (dados["nave_x"], dados["nave_y"]), 14, "CIMA")

        elif estado_jogo == 'VITORIA_ESPERA':
            # Cria partículas roxas no Boss
            for _ in range(3):
                dados["particulas"].append({
                    "x": dados["nave_mae"]["x"] + 50, "y": dados["nave_mae"]["y"] + 50,
                    "velocidade_x": random.uniform(-5, 5), "velocidade_y": random.uniform(-5, 5),
                    "tempo_vida": 40, "cor": ROXO
                })
            # Desenha o Boss parado explodindo
            pygame.draw.rect(tela, ROXO, (dados["nave_mae"]["x"], dados["nave_mae"]["y"], 100, 100))

        # Muda de estado apenas quando o tempo realmente zerar
        if dados["fim_tempo"] <= 0:
            estado_jogo = 'VITORIA' if estado_jogo == 'VITORIA_ESPERA' else 'DERROTA'

    if estado_jogo == 'JOGANDO':
        # UI Prioritária
        desenhar_avisos(tela, dados, delta_tempo)

        # Jogador (Triângulo Centralizado + Auras)
        # Jogador (visível em JOGANDO e DERROTA_ESPERA)
        desenhar_jogador(tela, dados, agora)

        # Inimigos e Itens

        desenhar_inimigos(tela, dados)

        desenhar_itens(tela, dados)

        desenhar_nave_mae(tela, dados, estado_jogo)

        desenhar_lasers(tela, dados)

        # HUD
        desenhar_painel(tela, dados)

    elif estado_jogo == 'INICIO':
        desenhar_inicio(tela)

    elif estado_jogo == 'VITORIA':
        desenhar_vitoria(tela, dados)

    elif estado_jogo == 'DERROTA':
        desenhar_derrota(tela, dados)

    pygame.display.flip()
    relogio.tick(60)
