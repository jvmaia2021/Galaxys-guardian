"""Reúne as funções responsáveis pelas telas e elementos visuais da interface."""

import sys
import random
import time
import math

import pygame
pygame.font.init()

from config import ALTURA, LARGURA, VERSAO
from config import BRANCO, PRETO, VERDE, AMARELO, CIANO, VERMELHO, LARANJA, AZUL
from  efeitos import desenhar_estrelas

# --- Configurações e dicas ---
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

# --- Funções ---

def desenhar_fundo(tela, estrelas):
    """Exibe o fundo com estrelas."""

    tela.fill(PRETO)
    desenhar_estrelas(tela, estrelas)

def gerenciar_fundo_organico(tela):
    """Atualiza e desenha as naves decorativas do fundo."""

    agora = time.time()
    if agora > dados_fundo["proximo_surgimento"] and len(dados_fundo["naves"]) == 0:
        if random.random() < 0.05:
            lider = {"x": -50, "y": random.randint(100, 500), "angulo": random.uniform(-0.5, 0.5), "cor": BRANCO, "velocidade": 3}

            dados_fundo["naves"].append(lider)

            for i in range(random.randint(1, 2)):
                dados_fundo["naves"].append(
                    {"x": -80 - (i * 30), "y": lider["y"], "angulo": lider["angulo"], "cor": AZUL, "velocidade": 3, "atraso": True})

            dados_fundo["proximo_surgimento"] = agora + random.randint(10, 20)

    for nave_fundo in dados_fundo["naves"][:]:
        nave_fundo["angulo"] += random.uniform(-0.02, 0.02)
        nave_fundo["x"] += math.cos(nave_fundo["angulo"]) * nave_fundo["velocidade"]
        nave_fundo["y"] += math.sin(nave_fundo["angulo"]) * nave_fundo["velocidade"]
        pontos = [
            (nave_fundo["x"] + math.cos(nave_fundo["angulo"]) * 10, nave_fundo["y"] + math.sin(nave_fundo["angulo"]) * 10),
            (nave_fundo["x"] + math.cos(nave_fundo["angulo"] + 2.5) * 7, nave_fundo["y"] + math.sin(nave_fundo["angulo"] + 2.5) * 7),
            (nave_fundo["x"] + math.cos(nave_fundo["angulo"] - 2.5) * 7, nave_fundo["y"] + math.sin(nave_fundo["angulo"] - 2.5) * 7)
        ]

        pygame.draw.polygon(tela, nave_fundo["cor"], pontos)

        if nave_fundo["x"] > LARGURA + 200 or nave_fundo["x"] < -200 or nave_fundo["y"] > ALTURA + 200 or nave_fundo["y"] < -200:
            dados_fundo["naves"].remove(nave_fundo)


def mostrar_carregamento(tela,estrelas):
    """Exibe a animação de carregamento e aguarda a confirmação do jogador."""

    relogio_carregamento = pygame.time.Clock()
    #estrelas_carregamento = [
     #   {"x": random.randint(0, LARGURA), "y": random.randint(0, ALTURA), "velocidade": random.randint(1, 3)}
      #  for _ in range(40)]
    dica = random.choice(DICAS)
    ultimo_troca_dica = time.time()
    progresso = 0
    esperando = True

    while esperando:
        tempo_atual = time.time()
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if progresso >= 100 and evento.type == pygame.KEYDOWN: esperando = False

        desenhar_fundo(tela,estrelas)
        gerenciar_fundo_organico(tela)
        largura_barra, altura_barra = 300, 20
        barra_x, barra_y = LARGURA // 2 - largura_barra // 2, ALTURA // 2
        pygame.draw.rect(tela, BRANCO, (barra_x, barra_y, largura_barra, altura_barra), 2)
        pygame.draw.rect(tela, VERDE, (barra_x + 2, barra_y + 2, min(progresso, 100) * 2.96, altura_barra - 4))

        #for estrela in estrelas_carregamento:
         #   estrela["y"] += estrela["velocidade"]
          #  if estrela["y"] > ALTURA:
           #     estrela["y"] = 0
            #    estrela["x"] = random.randint(0, LARGURA)

            #pygame.draw.circle(tela, BRANCO, (estrela["x"], estrela["y"]), 1)

        if progresso < 100:
            texto_status = fonte_media.render(
                "RECALIBRANDO SISTEMAS...",
                True, BRANCO
            )
            progresso += 0.6

        else:
            texto_status = fonte_media.render(
                "DECOLAGEM AUTORIZADA!",
                True, VERDE
            )
            texto_tecla = fonte_pequena.render(
                "PRESSIONE QUALQUER TECLA",
                True, BRANCO
            )
            tela.blit(texto_tecla, (LARGURA // 2 - texto_tecla.get_width() // 2, barra_y + 80))
            if tempo_atual - ultimo_troca_dica >= 3:
                dica = random.choice(DICAS)
                ultimo_troca_dica = tempo_atual

        tela.blit(texto_status, (LARGURA // 2 - texto_status.get_width() // 2, barra_y - 50))
        texto_dica = fonte_pequena.render(dica, True, AMARELO)
        tela.blit(texto_dica, (LARGURA // 2 - texto_dica.get_width() // 2, barra_y + 40))
        pygame.display.flip()
        relogio_carregamento.tick(60)

def desenhar_inicio(tela):
    """Desenha a tela inicial com o título e a instrução para começar a partida."""

    titulo = fonte_grande.render(
        "GALAXY'S GUARDIAN",
        True, BRANCO
    )
    tela.blit(titulo, (LARGURA // 2 - titulo.get_width() // 2, 220))
    subtitulo = fonte_pequena.render(
        "PRESSIONE ESPAÇO PARA INICIAR",
        True, AMARELO
    )
    tela.blit(subtitulo, (LARGURA // 2 - subtitulo.get_width() // 2, 320))

def desenhar_vitoria(tela, dados):
    """Desenha a tela de vitória com a pontuação final da partida."""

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
    texto_pontos = fonte_pequena.render(
        f"PONTUAÇÃO FINAL: {int(dados['pontos'])}",
        True, BRANCO
    )
    tela.blit(texto_pontos, (LARGURA // 2 - texto_pontos.get_width() // 2, 330))
    texto_voltar = fonte_pequena.render(
        "PRESSIONE QUALQUER TECLA PARA VOLTAR AO INÍCIO",
        True, CIANO
    )
    tela.blit(texto_voltar, (LARGURA // 2 - texto_voltar.get_width() // 2, 390))

def desenhar_derrota(tela, dados):
    """Desenha a tela de derrota com a pontuação final da partida."""

    titulo = fonte_grande.render(
        "MISSÃO FRACASSADA",
        True, VERMELHO
    )
    tela.blit(titulo, (LARGURA // 2 - titulo.get_width() // 2, 150))
    subtitulo = fonte_media.render(
        "Hoje não foi um bom dia para os",
        True, BRANCO
    )
    tela.blit(subtitulo, (LARGURA // 2 - subtitulo.get_width() // 2, 230))
    texto_nome = fonte_media.render(
        "Guardiões da Galáxia.",
        True, BRANCO
    )
    tela.blit(texto_nome, (LARGURA // 2 - texto_nome.get_width() // 2, 270))
    texto_mensagem_um = fonte_pequena.render(
        "Mas não desista. Retorne à sua nave",
        True, BRANCO
    )
    tela.blit(texto_mensagem_um, (LARGURA // 2 - texto_mensagem_um.get_width() // 2, 320))
    texto_mensagem_dois = fonte_pequena.render(
        "e tente novamente.",
        True, BRANCO
    )
    tela.blit(texto_mensagem_dois, (LARGURA // 2 - texto_mensagem_dois.get_width() // 2, 350))
    texto_pontos = fonte_pequena.render(
        f"PONTUAÇÃO FINAL: {int(dados['pontos'])}",
        True, VERMELHO
    )
    tela.blit(texto_pontos, (LARGURA // 2 - texto_pontos.get_width() // 2, 400))
    texto_voltar = fonte_pequena.render(
        "PRESSIONE QUALQUER TECLA PARA RECOMEÇAR",
        True, AMARELO
    )
    tela.blit(texto_voltar, (LARGURA // 2 - texto_voltar.get_width() // 2, 450))

def desenhar_painel(tela, dados):
    """Desenha o painel com a pontuação, vidas, munição, escudo e fase atual."""

    tela.blit(fonte_pequena.render(
        f"PONTOS: {int(dados['pontos'])}",
        True, AMARELO), (15, 15)
    )
    tela.blit(fonte_pequena.render(
        f"VIDAS: {dados['vidas']}",
        True, VERDE), (15, 45)
    )
    tela.blit(fonte_pequena.render(
        f"LASER: {dados['tiros']}",
        True, CIANO), (15, 75)
    )
    if dados["escudo"] > 0: tela.blit(fonte_pequena.render(
        f"ESCUDO: {dados['escudo']}",
        True, LARANJA), (15, 105)
    )
    tela.blit(fonte_pequena.render(
        f"FASE: {dados['fase']}",
        True, BRANCO), (LARGURA - 110, 15)
    )

def desenhar_avisos(tela, dados, delta_tempo):
    """Exibe avisos da partida e atualiza a duração das mensagens temporárias."""

    mensagem, cor_mensagem = None, BRANCO
    if dados["vidas"] <= 2:
        mensagem, cor_mensagem = "! PRIORIDADE: ESTADO CRÍTICO DE VIDA !", VERDE

    elif dados["estado_jogador"] == "PENALIZADO":
        mensagem, cor_mensagem = "!!! SISTEMAS DE ARMAS DESATIVADOS !!!", VERMELHO

    elif dados["estado_jogador"] == "REATIVANDO":
        mensagem, cor_mensagem = "REATIVANDO SISTEMAS...", CIANO

    elif dados["fase"] >= 9:
        mensagem, cor_mensagem = "ALERTA: RASTRO DA NAVE MÃE DETECTADO!", VERMELHO

    elif dados["tempo_zona"] >= 2:
        mensagem, cor_mensagem = "AVISO: VOCÊ ESTÁ NA ZONA DE CONFORTO!", AMARELO

    if mensagem:
        texto = fonte_pequena.render(mensagem, True, cor_mensagem)
        tela.blit(texto, (LARGURA // 2 - texto.get_width() // 2, 25))

    if dados["mensagem_tempo"] > 0:
        dados["mensagem_tempo"] -= delta_tempo
        texto = fonte_pequena.render(dados["mensagem_texto"], True, dados["mensagem_cor"])
        tela.blit(texto, (LARGURA // 2 - texto.get_width() // 2, 55))

    if dados["tempo_zona"] >= 2:
        transparencia = int(80 + 60 * math.sin(time.time() * 3))
        superficie_linha = pygame.Surface((LARGURA, 2))
        superficie_linha.set_alpha(transparencia)
        superficie_linha.fill(AMARELO)
        tela.blit(superficie_linha, (0, dados["zona_y_limite"]))
