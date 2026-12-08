import sys
import random
import time
import math

import pygame
pygame.font.init()

from config import ALTURA, LARGURA, VERSAO
from config import BRANCO, PRETO, VERDE, AMARELO, CIANO, VERMELHO, LARANJA, AZUL

# --- Fontes ---
fonte_p = pygame.font.SysFont("arial", 22, bold=True)
fonte_m = pygame.font.SysFont("arial", 35, bold=True)
fonte_g = pygame.font.SysFont("arial", 60, bold=True)

dados_fundo = {"naves": [], "proximo_spawn": time.time() + 5}

DICAS = [
    "DICA: O escudo laranja consome 20 pontos por impacto!",
    "DICA: Você fica imune enquanto recupera os sistemas.",
    "DICA: Agora você precisa de pontos para subir de fase!",
    "DICA: Os triângulos indicam a direção dos inimigos.",
    "DICA: A linha da zona de conforto aparece após 2 segundos.",
    "DICA: No nível 10, o Boss destruirá sua nave em segundos!",
    "DICA: Guarde lasers para as naves azuis rápidas.",
    "DICA: Quadrados verdes recuperam sua vida.",
    "DICA: O Boss tem um escudo, acerte o centro branco!",
    "DICA: Quadrados amarelos te dão mais pontos!",
    "Alguem realmente lê isso?",
    "DICA: Quadrados Ciano recarregam seus Lazers",
    "DICA: A Nave Roxa não é sua amiga!",
    "Vamos salvar a galáxia?",
    "Nós somos os vilões?",
    "Quem é esse tal de Mestre Yoga?",
    "Já não existe uma franquia com esse nome?",
    "DICA: É mais facil ganhar se você não bater!",
    "DICA: As naves que vêm da lateral são inimigas!",
    "DICA: A cada 50 pontos você sobre de fase!",
    "Existem gatos galáticos?",
    "DICA: Aperte espaço para atirar!",
    "Fui atingido! Alguém me ouve?",
    "DICA: Saia da Zona de Conforto",
    "DICA: A Zona de Conforto tira seus pontos!",
    "De quem foi essa maldita ideia?",
    "A Zona de Conforto não faz sentido!",
    f"Você está jogando a versão {VERSAO}",
    "Não adicionamos nada na última atualização!"
]
def gerenciar_fundo_organico(tela):
    agora = time.time()
    # Spawn controlado: chance baixa e respeitando tempo
    if agora > dados_fundo["proximo_spawn"] and len(dados_fundo["naves"]) == 0:
        if random.random() < 0.05:
            # Cria a branca (líder)
            lider = {"x": -50, "y": random.randint(100, 500), "ang": random.uniform(-0.5, 0.5), "cor": BRANCO, "vel": 3}
            dados_fundo["naves"].append(lider)
            # Cria 1 ou 2 azuis seguindo
            for i in range(random.randint(1, 2)):
                dados_fundo["naves"].append(
                    {"x": -80 - (i * 30), "y": lider["y"], "ang": lider["ang"], "cor": AZUL, "vel": 3, "atraso": True})
            dados_fundo["proximo_spawn"] = agora + random.randint(10, 20)  # Demora para aparecer de novo

    for n in dados_fundo["naves"][:]:
        # Movimento com leve curva (ajuste de rota)
        n["ang"] += random.uniform(-0.02, 0.02)
        n["x"] += math.cos(n["ang"]) * n["vel"]
        n["y"] += math.sin(n["ang"]) * n["vel"]

        # Desenho com rotação (usando math.degrees para converter o ângulo)
        # Como o seu desenhar_triangulo é fixo, podemos usar uma versão simples aqui:
        pontos = [
            (n["x"] + math.cos(n["ang"]) * 10, n["y"] + math.sin(n["ang"]) * 10),
            (n["x"] + math.cos(n["ang"] + 2.5) * 7, n["y"] + math.sin(n["ang"] + 2.5) * 7),
            (n["x"] + math.cos(n["ang"] - 2.5) * 7, n["y"] + math.sin(n["ang"] - 2.5) * 7)
        ]
        pygame.draw.polygon(tela, n["cor"], pontos)

        # Remove apenas se sair muito da tela
        if n["x"] > LARGURA + 200 or n["x"] < -200 or n["y"] > ALTURA + 200 or n["y"] < -200:
            dados_fundo["naves"].remove(n)


def mostrar_carregamento(tela):
    relogio_loading = pygame.time.Clock()
    estrelas_loading = [
        {"x": random.randint(0, LARGURA), "y": random.randint(0, ALTURA), "vel": random.randint(1, 3)}
        for _ in range(40)
    ]
    dica = random.choice(DICAS)  # INICIALIZAR AQUI
    ultimo_troca_dica = time.time()  # INICIALIZAR AQUI
    progresso = 0
    esperando = True
    while esperando:
        tempo_atual = time.time()  # MOVER PARA DENTRO DO LOOP
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if progresso >= 100 and evento.type == pygame.KEYDOWN: esperando = False

        tela.fill(PRETO)

        gerenciar_fundo_organico(tela)

        larg_b, alt_b = 300, 20
        x_b, y_b = LARGURA // 2 - larg_b // 2, ALTURA // 2
        pygame.draw.rect(tela, BRANCO, (x_b, y_b, larg_b, alt_b), 2)
        pygame.draw.rect(tela, VERDE, (x_b + 2, y_b + 2, min(progresso, 100) * 2.96, alt_b - 4))

        for e in estrelas_loading:
            e["y"] += e["vel"]
            if e["y"] > ALTURA:
                e["y"] = 0
                e["x"] = random.randint(0, LARGURA)
            pygame.draw.circle(tela, BRANCO, (e["x"], e["y"]), 1)

        if progresso < 100:
            txt = fonte_m.render("RECALIBRANDO SISTEMAS...", True, BRANCO)
            progresso += 0.6
        else:
            txt = fonte_m.render("DECOLAGEM AUTORIZADA!", True, VERDE)
            txt_k = fonte_p.render("PRESSIONE QUALQUER TECLA", True, BRANCO)
            tela.blit(txt_k, (LARGURA // 2 - txt_k.get_width() // 2, y_b + 80))
            # Trocar dica a cada 5 segundos após carregar
            if tempo_atual - ultimo_troca_dica >= 3:
                dica = random.choice(DICAS)
                ultimo_troca_dica = tempo_atual

        tela.blit(txt, (LARGURA // 2 - txt.get_width() // 2, y_b - 50))
        txt_d = fonte_p.render(dica, True, AMARELO)
        tela.blit(txt_d, (LARGURA // 2 - txt_d.get_width() // 2, y_b + 40))
        pygame.display.flip()
        relogio_loading.tick(60)

def desenhar_inicio(tela):
    t1 = fonte_g.render("GALAXY'S GUARDIAN", True, BRANCO)
    tela.blit(t1, (LARGURA // 2 - t1.get_width() // 2, 220))
    t2 = fonte_p.render("PRESSIONE ESPAÇO PARA INICIAR", True, AMARELO)
    tela.blit(t2, (LARGURA // 2 - t2.get_width() // 2, 320))

def desenhar_vitoria(tela, dados):
    t1 = fonte_g.render("VITÓRIA!", True, VERDE)
    tela.blit(t1, (LARGURA // 2 - t1.get_width() // 2, 130))
    t2 = fonte_m.render(
        "Você derrotou os invasores da galáxia!",
        True, BRANCO
    )
    tela.blit(t2, (LARGURA // 2 - t2.get_width() // 2, 210))
    t3 = fonte_p.render(
        "Após uma longa jornada, a nave-mãe foi destruída.",
        True, AMARELO
    )
    tela.blit(t3, (LARGURA // 2 - t3.get_width() // 2, 250))
    t4 = fonte_p.render(
        "Os povos celebram... mas será este o fim?",
        True, AMARELO
    )
    tela.blit(t4, (LARGURA // 2 - t4.get_width() // 2, 280))
    t_s = fonte_p.render(f"SCORE FINAL: {int(dados['pontos'])}", True, BRANCO)
    tela.blit(t_s, (LARGURA // 2 - t_s.get_width() // 2, 330))
    t_r = fonte_p.render("PRESSIONE QUALQUER TECLA PARA VOLTAR AO INÍCIO", True, CIANO)
    tela.blit(t_r, (LARGURA // 2 - t_r.get_width() // 2, 390))

def desenhar_derrota(tela, dados):
    t1 = fonte_g.render("MISSÃO FRACASSADA", True, VERMELHO)
    tela.blit(t1, (LARGURA // 2 - t1.get_width() // 2, 150))
    t2 = fonte_m.render("Hoje não foi um bom dia para os", True, BRANCO)
    tela.blit(t2, (LARGURA // 2 - t2.get_width() // 2, 230))
    t3 = fonte_m.render("Guardiões da Galáxia.", True, BRANCO)
    tela.blit(t3, (LARGURA // 2 - t3.get_width() // 2, 270))
    t4 = fonte_p.render("Mas não desista. Retorne à sua nave", True, BRANCO)
    tela.blit(t4, (LARGURA // 2 - t4.get_width() // 2, 320))
    t5 = fonte_p.render("e tente novamente.", True, BRANCO)
    tela.blit(t5, (LARGURA // 2 - t5.get_width() // 2, 350))
    t_s = fonte_p.render(f"SCORE FINAL: {int(dados['pontos'])}", True, VERMELHO)
    tela.blit(t_s, (LARGURA // 2 - t_s.get_width() // 2, 400))
    t_r = fonte_p.render("PRESSIONE QUALQUER TECLA PARA RECOMEÇAR", True, AMARELO)
    tela.blit(t_r, (LARGURA // 2 - t_r.get_width() // 2, 450))

def desenhar_painel(tela, dados):
    tela.blit(fonte_p.render(f"PONTOS: {int(dados['pontos'])}", True, AMARELO), (15, 15))
    tela.blit(fonte_p.render(f"VIDAS: {dados['vidas']}", True, VERDE), (15, 45))
    tela.blit(fonte_p.render(f"LASER: {dados['tiros']}", True, CIANO), (15, 75))
    if dados["escudo"] > 0: tela.blit(fonte_p.render(f"ESCUDO: {dados['escudo']}", True, LARANJA), (15, 105))
    tela.blit(fonte_p.render(f"FASE: {dados['nivel']}", True, BRANCO), (LARGURA - 110, 15))

def desenhar_avisos(tela, dados, dt):
    mensagem, cor_m = None, BRANCO
    if dados["vidas"] <= 2:
        mensagem, cor_m = "! PRIORIDADE: ESTADO CRÍTICO DE VIDA !", VERDE
    elif dados["estado"] == "PENALIZADO":
        mensagem, cor_m = "!!! SISTEMAS DE ARMAS DESATIVADOS !!!", VERMELHO
    elif dados["estado"] == "REATIVANDO":
        mensagem, cor_m = "REATIVANDO SISTEMAS...", CIANO
    elif dados["nivel"] >= 9:
        mensagem, cor_m = "ALERTA: RASTRO DA NAVE MÃE DETECTADO!", VERMELHO
    elif dados["tempo_zona"] >= 2:
        mensagem, cor_m = "AVISO: VOCÊ ESTÁ NA ZONA DE CONFORTO!", AMARELO
    if mensagem:
        txt = fonte_p.render(mensagem, True, cor_m)
        tela.blit(txt, (LARGURA // 2 - txt.get_width() // 2, 25))
    if dados["mensagem_timer"] > 0:
        dados["mensagem_timer"] -= dt
        txt = fonte_p.render(dados["mensagem_texto"], True, dados["mensagem_cor"])
        tela.blit(txt, (LARGURA // 2 - txt.get_width() // 2, 55))

    # Linha da Zona de Conforto (independente de avisos)
    if dados["tempo_zona"] >= 2:
        alpha = int(80 + 60 * math.sin(time.time() * 3))
        s = pygame.Surface((LARGURA, 2))
        s.set_alpha(alpha)
        s.fill(AMARELO)
        tela.blit(s, (0, dados["zona_y_limite"]))
