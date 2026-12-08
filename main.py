
import pygame
import random
import math

# Inicializacao
pygame.init()

# Configuracoes
LARGURA = 800
ALTURA = 600
FPS = 60
TEMPO_VITORIA = 60

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Corsa Racing 2.0")
relogio = pygame.time.Clock()

# Cores
BRANCO = (255, 255, 255)
PRETO = (20, 20, 20)
AMARELO = (255, 210, 0)
VERDE = (35, 115, 45)
CINZA = (65, 65, 65)
VERMELHO = (220, 45, 45)
AZUL = (40, 110, 220)
LARANJA = (255, 130, 30)

# Fontes
fonte_titulo = pygame.font.SysFont("arial", 65, bold=True)
fonte_media = pygame.font.SysFont("arial", 35, bold=True)
fonte_texto = pygame.font.SysFont("arial", 23)

# Rodovia
PISTA_ESQUERDA = 160
PISTA_DIREITA = 640

FAIXAS = [240, 400, 560]
CORREDORES = [320, 480]

# Dimensoes dos veiculos
CARRO_LARGURA = 48
CARRO_ALTURA = 88

MOTO_LARGURA = 22
MOTO_ALTURA = 55

# Jogador
jogador = pygame.Rect(376, 470, 48, 88)

inimigos = []

# Variaveis
estado = "menu"
pontuacao = 0
tempo = 0
deslocamento = 0
contador_inimigos = 0


# Centralizar textos
def escrever(texto, fonte, cor, y):

    imagem = fonte.render(texto, True, cor)
    x = (LARGURA - imagem.get_width()) // 2
    tela.blit(imagem, (x, y))


# Desenhar carros
def desenhar_carro(carro, cor):

    x = carro.x
    y = carro.y

    # Sombra
    pygame.draw.rect(
        tela, (25, 25, 25),
        (x + 4, y + 5, 48, 88),
        border_radius=10
    )

    # Pneus
    pygame.draw.rect(tela, PRETO, (x - 4, y + 12, 9, 20))
    pygame.draw.rect(tela, PRETO, (x + 43, y + 12, 9, 20))
    pygame.draw.rect(tela, PRETO, (x - 4, y + 60, 9, 20))
    pygame.draw.rect(tela, PRETO, (x + 43, y + 60, 9, 20))

    # Carroceria
    pygame.draw.rect(tela, cor, carro, border_radius=9)

    pygame.draw.rect(
        tela, (150, 150, 150),
        carro, 1, border_radius=9
    )

    # Parabrisa
    pygame.draw.polygon(
        tela, (100, 155, 180),
        [
            (x + 9, y + 23),
            (x + 39, y + 23),
            (x + 35, y + 37),
            (x + 13, y + 37)
        ]
    )

    # Vidro traseiro
    pygame.draw.rect(
        tela, (85, 125, 150),
        (x + 10, y + 57, 28, 12),
        border_radius=3
    )

    # Farois
    pygame.draw.rect(tela, BRANCO, (x + 5, y + 3, 12, 6))
    pygame.draw.rect(tela, BRANCO, (x + 31, y + 3, 12, 6))

    # Lanternas
    pygame.draw.rect(tela, VERMELHO, (x + 4, y + 78, 12, 6))
    pygame.draw.rect(tela, VERMELHO, (x + 32, y + 78, 12, 6))

    # Placa
    pygame.draw.rect(
        tela, BRANCO,
        (x + 17, y + 79, 14, 5)
    )


# Desenhar motocicletas
def desenhar_moto(moto, cor):

    x = moto.x
    y = moto.y

    # Sombra
    pygame.draw.ellipse(
        tela, (30, 30, 30),
        (x + 3, y + 4, 22, 55)
    )

    # Pneu dianteiro
    pygame.draw.rect(
        tela, PRETO,
        (x + 7, y, 8, 16),
        border_radius=4
    )

    # Pneu traseiro
    pygame.draw.rect(
        tela, PRETO,
        (x + 7, y + 39, 8, 16),
        border_radius=4
    )

    # Carenagem
    pygame.draw.rect(
        tela, cor,
        (x + 3, y + 9, 16, 36),
        border_radius=7
    )

    # Guidao
    pygame.draw.rect(
        tela, (180, 180, 180),
        (x, y + 12, 22, 4),
        border_radius=2
    )

    # Farol
    pygame.draw.rect(
        tela, BRANCO,
        (x + 6, y + 7, 10, 5),
        border_radius=2
    )

    # Corpo do motociclista
    pygame.draw.ellipse(
        tela, PRETO,
        (x + 3, y + 22, 16, 20)
    )

    # Capacete
    pygame.draw.circle(
        tela, BRANCO,
        (x + 11, y + 23), 8
    )

    # Viseira
    pygame.draw.rect(
        tela, (60, 100, 130),
        (x + 5, y + 17, 12, 5),
        border_radius=2
    )

    # Lanterna traseira
    pygame.draw.rect(
        tela, VERMELHO,
        (x + 6, y + 44, 10, 5)
    )


# Desenhar rodovia
def desenhar_pista():

    tela.fill(VERDE)

    # Asfalto
    pygame.draw.rect(
        tela, CINZA,
        (160, 0, 480, ALTURA)
    )

    # Acostamentos
    pygame.draw.rect(
        tela, (110, 110, 110),
        (145, 0, 15, ALTURA)
    )

    pygame.draw.rect(
        tela, (110, 110, 110),
        (640, 0, 15, ALTURA)
    )

    # Linhas laterais
    pygame.draw.line(
        tela, BRANCO,
        (160, 0), (160, ALTURA), 5
    )

    pygame.draw.line(
        tela, BRANCO,
        (640, 0), (640, ALTURA), 5
    )

    # Faixas tracejadas
    for x in [320, 480]:

        for y in range(-100, ALTURA, 100):

            pygame.draw.rect(
                tela, BRANCO,
                (x - 3, y + int(deslocamento % 100), 6, 50)
            )

    # Arvores
    for y in range(-120, ALTURA, 120):

        posicao = y + int(deslocamento % 120)

        for x in [65, 735]:

            pygame.draw.circle(
                tela, (20, 75, 30),
                (x, posicao), 26
            )

            pygame.draw.circle(
                tela, (45, 145, 55),
                (x - 5, posicao - 5), 20
            )


# Menu inicial
def menu():

    desenhar_pista()

    painel = pygame.Surface((720, 520), pygame.SRCALPHA)
    painel.fill((10, 10, 10, 235))
    tela.blit(painel, (40, 40))

    escrever("CORSA RACING", fonte_titulo, AMARELO, 65)

    escrever(
        "DESAFIO NA RODOVIA",
        fonte_media, BRANCO, 150
    )

    carro_menu = pygame.Rect(350, 210, 48, 88)
    moto_menu = pygame.Rect(430, 230, 22, 55)

    desenhar_carro(carro_menu, PRETO)
    desenhar_moto(moto_menu, LARANJA)

    escrever(
        "Desvie dos carros e motos por 60 segundos.",
        fonte_texto, BRANCO, 315
    )

    escrever(
        "SETAS - Movimentar o carro",
        fonte_texto, BRANCO, 360
    )

    escrever(
        "ENTER - Iniciar partida",
        fonte_texto, AMARELO, 410
    )

    escrever(
        "ESC - Sair",
        fonte_texto, BRANCO, 450
    )

    escrever(
        "Linguagem de Programacao Aplicada - 2026",
        fonte_texto, (160, 160, 160), 510
    )


# Reiniciar partida
def iniciar_jogo():

    global pontuacao, tempo
    global contador_inimigos, deslocamento

    jogador.x = 376
    jogador.y = 470

    inimigos.clear()

    pontuacao = 0
    tempo = 0
    contador_inimigos = 0
    deslocamento = 0


# Criar veiculos inimigos
def criar_inimigo():

    # 10% de chance de aparecer uma moto
    if random.random() < 0.10:

        tipo = "moto"
        faixa = random.choice(CORREDORES)

        largura = MOTO_LARGURA
        altura = MOTO_ALTURA

        multiplicador = 1.4
        pontos = 25

    else:

        tipo = "carro"
        faixa = random.choice(FAIXAS)

        largura = CARRO_LARGURA
        altura = CARRO_ALTURA

        multiplicador = 1.0
        pontos = 10

    # Evitar veiculos sobrepostos
    for inimigo in inimigos:

        if abs(inimigo["carro"].centerx - faixa) < 50:

            if inimigo["carro"].y < 130:
                return

    veiculo = pygame.Rect(
        faixa - largura // 2,
        -altura,
        largura,
        altura
    )

    cores = [
        VERMELHO,
        AZUL,
        AMARELO,
        BRANCO,
        LARANJA,
        (150, 150, 150),
        (160, 65, 180)
    ]

    inimigos.append({

        "carro": veiculo,
        "tipo": tipo,
        "cor": random.choice(cores),
        "y": float(-altura),
        "multiplicador": multiplicador,
        "pontos": pontos

    })


# Placar
def desenhar_placar():

    pygame.draw.rect(
        tela, PRETO,
        (0, 0, LARGURA, 55)
    )

    texto_pontos = fonte_texto.render(
        f"Pontos: {pontuacao}",
        True, BRANCO
    )

    restante = max(
        0, math.ceil(TEMPO_VITORIA - tempo)
    )

    texto_tempo = fonte_texto.render(
        f"Tempo: {restante}s",
        True, AMARELO
    )

    tela.blit(texto_pontos, (20, 15))
    tela.blit(texto_tempo, (650, 15))

    # Barra de progresso
    pygame.draw.rect(
        tela, CINZA,
        (250, 20, 300, 15),
        border_radius=5
    )

    progresso = int(
        300 * min(tempo / TEMPO_VITORIA, 1)
    )

    if progresso > 0:

        pygame.draw.rect(
            tela, (50, 210, 80),
            (250, 20, progresso, 15),
            border_radius=5
        )


# Tela de vitoria ou derrota
def tela_final(vitoria):

    desenhar_pista()

    painel = pygame.Surface((720, 460), pygame.SRCALPHA)
    painel.fill((10, 10, 10, 240))
    tela.blit(painel, (40, 70))

    if vitoria:

        escrever(
            "VITORIA!",
            fonte_titulo, (50, 220, 90), 110
        )

        escrever(
            "Voce completou o desafio!",
            fonte_texto, BRANCO, 210
        )

    else:

        escrever(
            "GAME OVER",
            fonte_titulo, VERMELHO, 110
        )

        escrever(
            "Voce colidiu com outro veiculo!",
            fonte_texto, BRANCO, 210
        )

    escrever(
        f"Pontuacao final: {pontuacao}",
        fonte_media, AMARELO, 275
    )

    escrever(
        "ENTER - Jogar novamente",
        fonte_texto, BRANCO, 370
    )

    escrever(
        "M - Voltar ao menu",
        fonte_texto, BRANCO, 410
    )

    escrever(
        "ESC - Sair",
        fonte_texto, BRANCO, 450
    )


# Loop principal
executando = True

while executando:

    dt = min(relogio.tick(FPS) / 1000, 0.05)

    # Eventos
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            executando = False

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_ESCAPE:
                executando = False

            if evento.key == pygame.K_RETURN:

                if estado in ["menu", "vitoria", "derrota"]:

                    iniciar_jogo()
                    estado = "jogo"

            if evento.key == pygame.K_m:
                estado = "menu"

    # Menu
    if estado == "menu":

        menu()

    # Partida
    elif estado == "jogo":

        tempo += dt

        # Dificuldade progressiva
        velocidade_inimigos = 300 + tempo * 8
        velocidade_jogador = 330

        deslocamento += velocidade_inimigos * dt
        deslocamento %= 600

        # Movimentacao do jogador
        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_LEFT]:

            jogador.x -= round(velocidade_jogador * dt)

        if teclas[pygame.K_RIGHT]:

            jogador.x += round(velocidade_jogador * dt)

        if teclas[pygame.K_UP]:

            jogador.y -= round(velocidade_jogador * dt)

        if teclas[pygame.K_DOWN]:

            jogador.y += round(velocidade_jogador * dt)

        # Limites horizontais
        jogador.x = max(

            PISTA_ESQUERDA + 8,

            min(
                jogador.x,
                PISTA_DIREITA - CARRO_LARGURA - 8
            )
        )

        # Limites verticais
        jogador.y = max(

            65,

            min(
                jogador.y,
                ALTURA - CARRO_ALTURA - 10
            )
        )

        # Geracao de inimigos
        contador_inimigos += dt

        intervalo = max(0.65, 1.5 - tempo * 0.012)

        if contador_inimigos >= intervalo:

            criar_inimigo()
            contador_inimigos = 0

        # Desenhar rodovia
        desenhar_pista()

        # Movimentacao dos veiculos
        for inimigo in inimigos[:]:

            veiculo = inimigo["carro"]

            velocidade = (
                velocidade_inimigos *
                inimigo["multiplicador"]
            )

            inimigo["y"] += velocidade * dt

            veiculo.y = int(inimigo["y"])

            # Escolher desenho do veiculo
            if inimigo["tipo"] == "moto":

                desenhar_moto(
                    veiculo, inimigo["cor"]
                )

            else:

                desenhar_carro(
                    veiculo, inimigo["cor"]
                )

            # Colisao
            if jogador.colliderect(veiculo):

                estado = "derrota"

            # Pontuacao
            if veiculo.top > ALTURA:

                inimigos.remove(inimigo)

                pontuacao += inimigo["pontos"]

        # Desenhar jogador
        desenhar_carro(jogador, PRETO)

        # Placar
        desenhar_placar()

        # Condicao de vitoria
        if tempo >= TEMPO_VITORIA and estado == "jogo":

            estado = "vitoria"

    # Derrota
    elif estado == "derrota":

        tela_final(False)

    # Vitoria
    elif estado == "vitoria":

        tela_final(True)

    pygame.display.flip()

pygame.quit()
