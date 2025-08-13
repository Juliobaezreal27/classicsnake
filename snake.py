import pygame
import random

pygame.init()

# Constantes do jogo
largura = 1040
altura = 800
tamanho_quadrado = 20

# Cores
preta = (0, 0, 0)
branca = (255, 255, 255)
vermelha = (255, 0, 0)
azul = (0, 0, 255)  # Cor azul adicionada

velocidade_jogo = 15
fonte = pygame.font.Font(None, 74)  # Fonte para "Game Over"

# Inicialização da tela
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Jogo da Cobrinha")
relogio = pygame.time.Clock()


def gerar_comida(largura, altura, tamanho_quadrado):
    """Gera as coordenadas da comida."""
    x = random.randrange(0, largura // tamanho_quadrado) * tamanho_quadrado
    y = random.randrange(0, altura // tamanho_quadrado) * tamanho_quadrado
    return x, y


def desenhar_cobra(tamanho_quadrado, pixels):
    """Desenha a cobra na tela."""
    for x, y in pixels:
        pygame.draw.rect(tela, branca, (x, y, tamanho_quadrado, tamanho_quadrado))


def desenhar_comida(tamanho_quadrado, comida_x, comida_y):
    """Desenha a comida na tela."""
    pygame.draw.rect(tela, vermelha, (comida_x, comida_y, tamanho_quadrado, tamanho_quadrado))


def mostrar_texto_centralizado(texto, cor, tamanho_fonte):
    fonte_local = pygame.font.Font(None, tamanho_fonte)
    texto_renderizado = fonte_local.render(texto, True, cor)
    tamanho_texto = texto_renderizado.get_size()
    x = (largura - tamanho_texto[0]) // 2
    y = (altura - tamanho_texto[1]) // 2
    tela.blit(texto_renderizado, (x, y))


def tela_inicio():
    tela.fill(preta)
    mostrar_texto_centralizado("Aperte qualquer tecla para iniciar", azul, 36)
    pygame.display.update()
    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.KEYDOWN:
                esperando = False
            if evento.type == pygame.QUIT:
                pygame.quit()
                quit()


def rodar_jogo():
    fim_jogo = False
    game_over = False
    x, y = largura // 2, altura // 2
    x_vel, y_vel = 0, 0
    tamanho_cobra = 1
    pixels = [[x, y]]
    comida_x, comida_y = gerar_comida(largura, altura, tamanho_quadrado)
    direcao = (0, 0)

    tela_inicio()

    while not game_over:
        while not fim_jogo:
            tela.fill(preta)

            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    game_over = True
                    fim_jogo = True
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_LEFT and direcao != (1, 0):
                        direcao = (-1, 0)
                    elif evento.key == pygame.K_RIGHT and direcao != (-1, 0):
                        direcao = (1, 0)
                    elif evento.key == pygame.K_UP and direcao != (0, 1):
                        direcao = (0, -1)
                    elif evento.key == pygame.K_DOWN and direcao != (0, -1):
                        direcao = (0, 1)

            x += direcao[0] * tamanho_quadrado
            y += direcao[1] * tamanho_quadrado

            if x >= largura or x < 0 or y >= altura or y < 0:
                fim_jogo = True

            pixels.append([x, y])
            if len(pixels) > tamanho_cobra:
                del pixels[0]


            for px, py in pixels[:-1]:
                if abs(px - x) < 1 and abs(py - y) < 1:
                    fim_jogo = True
                    break

            desenhar_comida(tamanho_quadrado, comida_x, comida_y)
            desenhar_cobra(tamanho_quadrado, pixels)
            pygame.display.update()
            relogio.tick(velocidade_jogo)

            if x == comida_x and y == comida_y:
                comida_x, comida_y = gerar_comida(largura, altura, tamanho_quadrado)
                tamanho_cobra += 1

        if fim_jogo:
            tela.fill(preta)
            mostrar_texto_centralizado("Game Over", vermelha, 74)
            pygame.display.update()
            pygame.time.delay(2000)


            fim_jogo = False

            x, y = largura // 2, altura // 2

            x_vel, y_vel = 0, 0

            tamanho_cobra = 1

            pixels = [[x, y]]

            comida_x, comida_y = gerar_comida(largura, altura, tamanho_quadrado)

            direcao = (0, 0)

            tela_inicio()

    pygame.quit()


rodar_jogo()