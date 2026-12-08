import sys
import random
import time
import math

import pygame
pygame.font.init()

from config import ALTURA, LARGURA, VERSAO
from config import BRANCO, PRETO, VERDE, AMARELO, CIANO, VERMELHO, LARANJA, AZUL

# --- Fontes ---
fonte_pequena = pygame.font.SysFont("arial", 22, bold=True)
fonte_media = pygame.font.SysFont("arial", 35, bold=True)
fonte_grande = pygame.font.SysFont("arial", 60, bold=True)

dados_fundo = {"naves": [], "proximo_surgimento": time.time() + 5}

DICAS = [
    "DICA: O escudo consome 20 pontos por impacto!",
    "DICA: Você fica imune enquanto recupera os sistemas.",
    "DICA: A linha da zona de conforto aparece após 2 segundos.",
    "DICA: No nível 10, a Nave-mãe destruirá você em segundos!",
    "DICA: Guarde lasers para as naves azuis rápidas.",
    "DICA: Quadrados verdes recuperam sua vida.",
    "DICA: A Nave-mãe tem um núcleo!",
    "DICA: Quadrados amarelos te dão mais pontos!",
    "Alguém realmente lê isso?",
    "DICA: Quadrados cianos recarregam seus lasers.",
    "DICA: As Sentinelas não são suas amigas!",
    "Vamos salvar a galáxia?",
    "Nós somos os vilões?",
    "Quem é esse tal de Mestre Yoga?",
    "Já não existe uma franquia com esse nome?",
    "DICA: É mais fácil ganhar se você não bater!",
    "DICA: As naves que vêm da lateral são inimigas!",
    "DICA: A cada 50 pontos você sobe de fase!",
    "Existem gatos galácticos?",
    "DICA: Aperte espaço para atirar!",
    "Fui atingido! Alguém me ouve?",
    "DICA: Saia da Zona de Conforto.",
    "DICA: A Zona de Conforto tira seus pontos!",
    "De quem foi essa maldita ideia?",
    "A Zona de Conforto não faz sentido!",
    f"Você está jogando a versão {VERSAO}",
    "Não adicionamos nada na última atualização!",
    "Este foi o primeiro jogo do criador, aproveite!",
    "Versões beta podem conter erros!",
    "Naves azuis podem mudar de nome em breve!",
    "O espaço aqui parece tão vazio, alguém deveria mudar isso..."
]
def gerenciar_fundo_organico(tela):
    agora = time.time()
    # Spawn controlado: chance baixa e respeitando tempo
    if agora > dados_fundo["proximo_surgimento"] and len(dados_fundo["naves"]) == 0:
        if random.random() < 0.05:
            # Cria a branca (líder)
            lider = {"x": -50, "y": random.randint(100, 500), "angulo": random.uniform(-0.5, 0.5), "cor": BRANCO, "velocidade": 3}
            dados_fundo["naves"].append(lider)
            # Cria 1 ou 2 azuis seguindo
            for i in range(random.randint(1, 2)):
                dados_fundo["naves"].append(
                    {"x": -80 - (i * 30), "y": lider["y"], "angulo": lider["angulo"], "cor": AZUL, "velocidade": 3, "atraso": True})
            dados_fundo["proximo_surgimento"] = agora + random.randint(10, 20)  # Demora para aparecer de novo

    for patrulheiros_fundo in dados_fundo["naves"][:]:
        # Movimento com leve curva (ajuste de rota)
        patrulheiros_fundo["angulo"] += random.uniform(-0.02, 0.02)
        patrulheiros_fundo["x"] += math.cos(patrulheiros_fundo["angulo"]) * patrulheiros_fundo["velocidade"]
        patrulheiros_fundo["y"] += math.sin(patrulheiros_fundo["angulo"]) * patrulheiros_fundo["velocidade"]

        # Desenho com rotação (usando math.degrees para converter o ângulo)
        # Como o seu desenhar_triangulo é fixo, podemos usar uma versão simples aqui:
        pontos = [
            (patrulheiros_fundo["x"] + math.cos(patrulheiros_fundo["angulo"]) * 10, patrulheiros_fundo["y"] + math.sin(patrulheiros_fundo["angulo"]) * 10),
            (patrulheiros_fundo["x"] + math.cos(patrulheiros_fundo["angulo"] + 2.5) * 7, patrulheiros_fundo["y"] + math.sin(patrulheiros_fundo["angulo"] + 2.5) * 7),
            (patrulheiros_fundo["x"] + math.cos(patrulheiros_fundo["angulo"] - 2.5) * 7, patrulheiros_fundo["y"] + math.sin(patrulheiros_fundo["angulo"] - 2.5) * 7)
        ]
        pygame.draw.polygon(tela, patrulheiros_fundo["cor"], pontos)

        # Remove apenas se sair muito da tela
        if patrulheiros_fundo["x"] > LARGURA + 200 or patrulheiros_fundo["x"] < -200 or patrulheiros_fundo["y"] > ALTURA + 200 or patrulheiros_fundo["y"] < -200:
            dados_fundo["naves"].remove(patrulheiros_fundo)


def mostrar_carregamento(tela):
    relogio_carregamento = pygame.time.Clock()
    estrelas_carregamento = [
        {"x": random.randint(0, LARGURA), "y": random.randint(0, ALTURA), "velocidade": random.randint(1, 3)}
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

        for e in estrelas_carregamento:
            e["y"] += e["velocidade"]
            if e["y"] > ALTURA:
                e["y"] = 0
                e["x"] = random.randint(0, LARGURA)
            pygame.draw.circle(tela, BRANCO, (e["x"], e["y"]), 1)

        if progresso < 100:
            txt = fonte_media.render("RECALIBRANDO SISTEMAS...", True, BRANCO)
            progresso += 0.6
        else:
            txt = fonte_media.render("DECOLAGEM AUTORIZADA!", True, VERDE)
            txt_k = fonte_pequena.render("PRESSIONE QUALQUER TECLA", True, BRANCO)
            tela.blit(txt_k, (LARGURA // 2 - txt_k.get_width() // 2, y_b + 80))
            # Trocar dica a cada 5 segundos após carregar
            if tempo_atual - ultimo_troca_dica >= 3:
                dica = random.choice(DICAS)
                ultimo_troca_dica = tempo_atual

        tela.blit(txt, (LARGURA // 2 - txt.get_width() // 2, y_b - 50))
        txt_d = fonte_pequena.render(dica, True, AMARELO)
        tela.blit(txt_d, (LARGURA // 2 - txt_d.get_width() // 2, y_b + 40))
        pygame.display.flip()
        relogio_carregamento.tick(60)

def desenhar_inicio(tela):
    titulo = fonte_grande.render("GALAXY'S GUARDIAN", True, BRANCO)
    tela.blit(titulo, (LARGURA // 2 - titulo.get_width() // 2, 220))
    subtitulo = fonte_pequena.render("PRESSIONE ESPAÇO PARA INICIAR", True, AMARELO)
    tela.blit(subtitulo, (LARGURA // 2 - subtitulo.get_width() // 2, 320))

def desenhar_vitoria(tela, dados):
    titulo = fonte_grande.render("VITÓRIA!", True, VERDE)
    tela.blit(titulo, (LARGURA // 2 - titulo.get_width() // 2, 130))
    subtitulo = fonte_media.render(
        "Você derrotou os invasores da galáxia!",
        True, BRANCO
    )
    tela.blit(subtitulo, (LARGURA // 2 - subtitulo.get_width() // 2, 210))
    texto_mensagem_um = fonte_pequena.render(
        "Após uma longa jornada, a nave-mãe foi destruída.",
        True, AMARELO
    )
    tela.blit(texto_mensagem_um, (LARGURA // 2 - texto_mensagem_um.get_width() // 2, 250))
    texto_mensagem_dois = fonte_pequena.render(
        "Os povos celebram... mas será este o fim?",
        True, AMARELO
    )
    tela.blit(texto_mensagem_dois, (LARGURA // 2 - texto_mensagem_dois.get_width() // 2, 280))
    texto_pontos = fonte_pequena.render(f"PONTUAÇÃO FINAL: {int(dados['pontos'])}", True, BRANCO)
    tela.blit(texto_pontos, (LARGURA // 2 - texto_pontos.get_width() // 2, 330))
    texto_voltar = fonte_pequena.render("PRESSIONE QUALQUER TECLA PARA VOLTAR AO INÍCIO", True, CIANO)
    tela.blit(texto_voltar, (LARGURA // 2 - texto_voltar.get_width() // 2, 390))

def desenhar_derrota(tela, dados):
    titulo = fonte_grande.render("MISSÃO FRACASSADA", True, VERMELHO)
    tela.blit(titulo, (LARGURA // 2 - titulo.get_width() // 2, 150))
    subtitulo = fonte_media.render("Hoje não foi um bom dia para os", True, BRANCO)
    tela.blit(subtitulo, (LARGURA // 2 - subtitulo.get_width() // 2, 230))
    texto_nome = fonte_media.render("Guardiões da Galáxia.", True, BRANCO)
    tela.blit(texto_nome, (LARGURA // 2 - texto_nome.get_width() // 2, 270))
    texto_mensagem_um = fonte_pequena.render("Mas não desista. Retorne à sua nave", True, BRANCO)
    tela.blit(texto_mensagem_um, (LARGURA // 2 - texto_mensagem_um.get_width() // 2, 320))
    texto_mensagem_dois = fonte_pequena.render("e tente novamente.", True, BRANCO)
    tela.blit(texto_mensagem_dois, (LARGURA // 2 - texto_mensagem_dois.get_width() // 2, 350))
    texto_pontos = fonte_pequena.render(f"PONTUAÇÃO FINAL: {int(dados['pontos'])}", True, VERMELHO)
    tela.blit(texto_pontos, (LARGURA // 2 - texto_pontos.get_width() // 2, 400))
    texto_voltar = fonte_pequena.render("PRESSIONE QUALQUER TECLA PARA RECOMEÇAR", True, AMARELO)
    tela.blit(texto_voltar, (LARGURA // 2 - texto_voltar.get_width() // 2, 450))

def desenhar_painel(tela, dados):
    tela.blit(fonte_pequena.render(f"PONTOS: {int(dados['pontos'])}", True, AMARELO), (15, 15))
    tela.blit(fonte_pequena.render(f"VIDAS: {dados['vidas']}", True, VERDE), (15, 45))
    tela.blit(fonte_pequena.render(f"LASER: {dados['tiros']}", True, CIANO), (15, 75))
    if dados["escudo"] > 0: tela.blit(fonte_pequena.render(f"ESCUDO: {dados['escudo']}", True, LARANJA), (15, 105))
    tela.blit(fonte_pequena.render(f"FASE: {dados['fase']}", True, BRANCO), (LARGURA - 110, 15))

def desenhar_avisos(tela, dados, delta_tempo):
    mensagem, cor_m = None, BRANCO
    if dados["vidas"] <= 2:
        mensagem, cor_m = "! PRIORIDADE: ESTADO CRÍTICO DE VIDA !", VERDE
    elif dados["estado_jogador"] == "PENALIZADO":
        mensagem, cor_m = "!!! SISTEMAS DE ARMAS DESATIVADOS !!!", VERMELHO
    elif dados["estado_jogador"] == "REATIVANDO":
        mensagem, cor_m = "REATIVANDO SISTEMAS...", CIANO
    elif dados["fase"] >= 9:
        mensagem, cor_m = "ALERTA: RASTRO DA NAVE MÃE DETECTADO!", VERMELHO
    elif dados["tempo_zona"] >= 2:
        mensagem, cor_m = "AVISO: VOCÊ ESTÁ NA ZONA DE CONFORTO!", AMARELO
    if mensagem:
        texto = fonte_pequena.render(mensagem, True, cor_m)
        tela.blit(texto, (LARGURA // 2 - texto.get_width() // 2, 25))
    if dados["mensagem_tempo"] > 0:
        dados["mensagem_tempo"] -= delta_tempo
        texto = fonte_pequena.render(dados["mensagem_texto"], True, dados["mensagem_cor"])
        tela.blit(texto, (LARGURA // 2 - texto.get_width() // 2, 55))

    # Linha da Zona de Conforto (independente de avisos)
    if dados["tempo_zona"] >= 2:
        alpha = int(80 + 60 * math.sin(time.time() * 3))
        s = pygame.Surface((LARGURA, 2))
        s.set_alpha(alpha)
        s.fill(AMARELO)
        tela.blit(s, (0, dados["zona_y_limite"]))
