"""Inicializa o jogo e executa seu loop principal."""

import random
import time
import sys

import pygame

from config import LARGURA, ALTURA, TITULO
from config import ROSA, ROXO, PRETO, BRANCO
from efeitos import desenhar_triangulo
from itens import criar_item, atualizar_itens, desenhar_itens
from jogador import mover_jogador, atirar, atualizar_zona, desenhar_jogador
from inimigos import criar_asteroide, criar_sentinela
from inimigos import atualizar_nave_mae, atualizar_asteroides, atualizar_sentinela, atualizar_patrulheiro
from inimigos import desenhar_inimigos, desenhar_nave_mae
from inimigos import disparar_ataque_nave_mae
from combate import atualizar_lasers, desenhar_lasers
from telas import mostrar_carregamento
from telas import desenhar_painel, desenhar_avisos, desenhar_vitoria, desenhar_derrota,desenhar_inicio

# --- Configurações de display ---
pygame.init()
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption(f"{TITULO}")

# --- Padrão de início ---
def reiniciar_jogo():
    """Cria e retorna o estado inicial de uma nova partida."""

    return {
        "nave_x": LARGURA // 2, "nave_y": ALTURA // 2,
        "vidas": 5, "pontos": 0, "fase": 1, "tiros": 10, "escudo": 5,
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
        "asteroides": [],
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

# --- Define o estado inicial ---
dados = reiniciar_jogo()
dados["fim_tempo"] = 0
estrelas = [{"x": random.randint(0, LARGURA), "y": random.randint(0, ALTURA), "velocidade": random.randint(1, 3)} for _ in range(50)]
relogio = pygame.time.Clock()
estado_jogo = 'INICIO'

TEMPO_ITEM = pygame.USEREVENT + 1
pygame.time.set_timer(TEMPO_ITEM, 10000)
TEMPO_ATAQUE_NAVE_MAE = pygame.USEREVENT + 2

# --- Loop principal ---
while True:
    agora = time.time()
    delta_tempo = relogio.get_time() / 1000
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if estado_jogo == 'JOGANDO':
            if evento.type == TEMPO_ITEM:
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
                dados["asteroides"] = [criar_asteroide(dados["fase"]) for _ in range(4)]
                estado_jogo = 'JOGANDO'

            elif estado_jogo in ['DERROTA', 'VITORIA']:
                estado_jogo = 'INICIO'

    if estado_jogo in ['JOGANDO', 'VITORIA_ESPERA', 'DERROTA_ESPERA']:
        mover_jogador(dados, estado_jogo)
        atualizar_zona(dados, delta_tempo)
        if dados["fase"] < 10 and dados["pontos"] >= dados["fase"] * 50:
            dados["fase"] += 1
            if dados["fase"] == 10:
                dados["nave_mae"]["ativo"] = True
                pygame.time.set_timer(TEMPO_ATAQUE_NAVE_MAE, 1000)
                dados["asteroides"].clear()

        retangulo_jogador = pygame.Rect(dados["nave_x"] - 12, dados["nave_y"] - 12, 24, 24)
        atualizar_asteroides(dados, retangulo_jogador)
        atualizar_patrulheiro(dados, retangulo_jogador)
        atualizar_sentinela(dados, retangulo_jogador)

        if estado_jogo == 'JOGANDO':
            chance_sentinela = 0.001 if dados["nave_mae"]["ativo"] else 0.0005
            if random.random() < chance_sentinela:
                dados["sentinelas"].append(criar_sentinela(dados["fase"]))
                dados["mensagem_texto"] = "CUIDADO: SENTINELA DETECTADA!"
                dados["mensagem_cor"] = ROXO
                dados["mensagem_tempo"] = 2

        atualizar_nave_mae(dados, delta_tempo, retangulo_jogador)
        if atualizar_lasers(dados) and estado_jogo == 'JOGANDO':
            estado_jogo = 'VITORIA_ESPERA'
            pygame.time.set_timer(TEMPO_ATAQUE_NAVE_MAE, 0)
            dados["fim_tempo"] = 2.5
            dados["particulas"].clear()
            for _ in range(70):
                dados["particulas"].append({"x": dados["nave_mae"]["x"] + 50, "y": dados["nave_mae"]["y"] + 50,
                    "velocidade_x": random.uniform(-3, 3), "velocidade_y": random.uniform(-3, 3),
                    "tempo_vida": random.randint(30, 60), "cor": ROXO})

        atualizar_itens(dados, retangulo_jogador)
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

    tela.fill(PRETO)
    for estrela in estrelas:
        estrela["y"] += estrela["velocidade"]
        if estrela["y"] > ALTURA: estrela["y"] = 0
        pygame.draw.circle(tela, BRANCO, (estrela["x"], estrela["y"]), 1)

    for particula in dados["particulas"][:]:
        particula["x"] += particula.get("velocidade_x", 0)
        particula["y"] += particula.get("velocidade_y", 0)
        particula["tempo_vida"] -= 1
        pygame.draw.circle(tela, particula.get("cor", BRANCO), (int(particula["x"]), int(particula["y"])), 2)
        if particula["tempo_vida"] <= 0:
            dados["particulas"].remove(particula)

    if estado_jogo in ['VITORIA_ESPERA', 'DERROTA_ESPERA']:
        dados["fim_tempo"] -= delta_tempo
        if estado_jogo == 'DERROTA_ESPERA':

            for _ in range(3):
                dados["particulas"].append({
                    "x": dados["nave_x"], "y": dados["nave_y"],
                    "velocidade_x": random.uniform(-3, 3), "velocidade_y": random.uniform(-3, 3),
                    "tempo_vida": 30, "cor": BRANCO
                })

            desenhar_triangulo(tela, BRANCO, (dados["nave_x"], dados["nave_y"]), 14, "CIMA")

        elif estado_jogo == 'VITORIA_ESPERA':
            for _ in range(3):
                dados["particulas"].append({
                    "x": dados["nave_mae"]["x"] + 50, "y": dados["nave_mae"]["y"] + 50,
                    "velocidade_x": random.uniform(-5, 5), "velocidade_y": random.uniform(-5, 5),
                    "tempo_vida": 40, "cor": ROXO
                })

            pygame.draw.rect(tela, ROXO, (dados["nave_mae"]["x"], dados["nave_mae"]["y"], 100, 100))

        if dados["fim_tempo"] <= 0:
            estado_jogo = 'VITORIA' if estado_jogo == 'VITORIA_ESPERA' else 'DERROTA'

    if estado_jogo == 'INICIO':
        desenhar_inicio(tela)

    elif estado_jogo == 'JOGANDO':
        desenhar_avisos(tela, dados, delta_tempo)
        desenhar_jogador(tela, dados, agora)
        desenhar_inimigos(tela, dados)
        desenhar_itens(tela, dados)
        desenhar_nave_mae(tela, dados, estado_jogo)
        desenhar_lasers(tela, dados)
        desenhar_painel(tela, dados)

    elif estado_jogo == 'VITORIA':
        desenhar_vitoria(tela, dados)

    elif estado_jogo == 'DERROTA':
        desenhar_derrota(tela, dados)

    pygame.display.flip()
    relogio.tick(60)
