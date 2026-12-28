"""Reúne as constantes de configuração e predefinições utilizadas em todo o jogo."""

# --- Versão do jogo ---
VERSAO = "26.1.2-beta"
TITULO = f"Galaxy's Guardian: versão {VERSAO}"

# --- Proporções de tela ---
LARGURA = 800
ALTURA = 600

# --- Cores ---
PRETO =  (0, 0, 0)
BRANCO = (255, 255, 255)
VERMELHO = (255, 50, 50)
AZUL = (0, 150, 255)
AMARELO = (255, 255, 0)
VERDE = (0, 255, 100)
CIANO = (0, 255, 255)
ROXO = (150, 0, 255)
LARANJA = (255, 165, 0)
ROSA = (255, 182, 193)

# --- Predefinições de Jogo ---

PREDEFINICOES_JOGO = {

}

PREDEFINICOES_JOGABILIDADE = {
    "vidas_emergencia" : 2,
    "fase_final" : 10,
    "pontos_fase" : 50,
    "fim_tempo_vitoria" : 2.5,
    "fim_tempo_derrota" : 2.0,
}

PREDEFINICOES_JOGADOR = {
    "centro_jogador_colisao" : 12,
    "largura_jogador_colisao" : 24,
    "altura_jogador_colisao" : 24,
    "tamanho_jogador" : 14,
    "cor_jogador": BRANCO,
    "cor_jogador_penalizado" : AMARELO
}

# --- Predefinições de particulas ---

particula_estouro_vitoria = {
    "quantidade": 70,
    "variacao_centro": 50,
    "velocidade_maxima_x": 3,
    "velocidade_minima_x": -3,
    "velocidade_maxima_y": 3,
    "velocidade_minima_y": -3,
    "tempo_vida_maximo": 60,
    "tempo_vida_minimo": 30,
    "cor" : ROXO,
    "raio": 2,
    "espessura": 0
}

particula_estouro_derrota = {
    "quantidade": 50,
    "variacao_centro": 0,
    "velocidade_maxima_x":4,
    "velocidade_minima_x":-4,
    "velocidade_maxima_y":4,
    "velocidade_minima_y":-4,
    "tempo_vida_maximo":50,
    "tempo_vida_minimo":30,
    "cor" : BRANCO,
    "raio": 2,
    "espessura": 0
}

particula_fogo_vitoria = {
    "quantidade": 3,
    "variacao_centro": 50,
    "velocidade_maxima_x":5,
    "velocidade_minima_x":-5,
    "velocidade_maxima_y":5,
    "velocidade_minima_y":-5,
    "tempo_vida_maximo":40,
    "tempo_vida_minimo":40,
    "cor": ROXO,
    "raio": 2,
    "espessura": 0
}

particula_fogo_derrota = {
    "quantidade": 3,
    "variacao_centro": 0,
    "velocidade_maxima_x":3,
    "velocidade_minima_x":-3,
    "velocidade_maxima_y":3,
    "velocidade_minima_y":-3,
    "tempo_vida_maximo":30,
    "tempo_vida_minimo":30,
    "cor": BRANCO,
    "raio": 2,
    "espessura": 0
}

particula_impacto_nave_mae = {
    "quantidade": 3,
    "variacao_centro": 0,
    "velocidade_maxima_x":2,
    "velocidade_minima_x":-2,
    "velocidade_maxima_y":2,
    "velocidade_minima_y":-2,
    "tempo_vida_maximo":30,
    "tempo_vida_minimo":30,
    "cor": BRANCO,
    "raio": 2,
    "espessura": 0
}
# --- Predefinicções de estrelas ---

predefinicao_estrelas = {
    "quantidade": 50,
    "posicao_x_minima": 0,
    "posicao_x_maxima": LARGURA,
    "posicao_y_minima": 0,
    "posicao_y_maxima": ALTURA,
    "velocidade_minima": 1,
    "velocidade_maxima": 3,
    "cor": BRANCO,
    "raio": 1,
    "espessura": 0
}

# --- Predefinições de auras ---

predefinicao_aura_plasma = {
    "cor": ROSA,
    "raio": 28,
    "espessura": 2
}

predefinicao_aura_tiro = {
    "cor": CIANO,
    "raio": 28,
    "espessura": 2
}

predefinicao_aura_escudo = {
    "cor": LARANJA,
    "raio": 32,
    "espessura": 2
}