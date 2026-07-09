import pygame
import random

pygame.init()

pygame.display.set_caption("Snake Game") #Nome do Jogo
largura, altura = 900, 600 #Configurações de tam de tela
tela = pygame.display.set_mode((largura, altura))
relogio = pygame.time.Clock()

#Cores RGB
preta = (0, 0, 0)
branco = (255, 255, 255)
vermelho = (255, 0, 0)
verde = (0, 255, 0)

#Parametro da cobra
tamanho_quadrado = 15
velocidade_jogo = 10

def gerar_comida(pixels_ocupados):
    while True:
        comida_x = round(random.randint(0, largura-tamanho_quadrado) / tamanho_quadrado) * tamanho_quadrado
        comida_y = round(random.randint(0, altura-tamanho_quadrado) / tamanho_quadrado) * tamanho_quadrado
        if (comida_x, comida_y) not in pixels_ocupados:
            return comida_x, comida_y

def desenhar_comida(tamanho, comida_x, comida_y):
    pygame.draw.rect(tela, verde, [comida_x, comida_y, tamanho, tamanho])

def desenhar_cobra(tamanho, pixels):
    for pixel in pixels:
        pygame.draw.rect(tela, branco,[pixel[0], pixel[1], tamanho, tamanho] )

def desenhar_pontuacao(pontuacao):
    fonte = pygame.font.SysFont("comicsans", 30)
    texto = fonte.render(f"Pontuação: {pontuacao}", True, vermelho)
    tela.blit(texto, [1, 1])

def selecionar_velocidade(tecla, velocidade_x, velocidade_y):
    #Só permite virar para um eixo se a cobra não estiver se movendo nesse eixo,
    #isso impede que ela inverta o sentido e morra instantaneamente
    if tecla == pygame.K_DOWN and velocidade_y == 0:
        return 0, tamanho_quadrado
    if tecla == pygame.K_UP and velocidade_y == 0:
        return 0, -tamanho_quadrado
    if tecla == pygame.K_RIGHT and velocidade_x == 0:
        return tamanho_quadrado, 0
    if tecla == pygame.K_LEFT and velocidade_x == 0:
        return -tamanho_quadrado, 0
    return velocidade_x, velocidade_y

def tela_fim_de_jogo(pontuacao):
    fonte_titulo = pygame.font.SysFont("comicsans", 45)
    fonte_texto = pygame.font.SysFont("comicsans", 25)

    titulo = fonte_titulo.render("Game Over", True, vermelho)
    texto_pontuacao = fonte_texto.render(f"Pontuação final: {pontuacao}", True, branco)
    texto_opcoes = fonte_texto.render("Pressione C para jogar novamente ou Q para sair", True, branco)

    aguardando = True
    while aguardando:
        tela.fill(preta)
        tela.blit(titulo, [largura/2 - titulo.get_width()/2, altura/2 - 70])
        tela.blit(texto_pontuacao, [largura/2 - texto_pontuacao.get_width()/2, altura/2])
        tela.blit(texto_opcoes, [largura/2 - texto_opcoes.get_width()/2, altura/2 + 40])
        pygame.display.update()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_q:
                    return False
                if evento.key == pygame.K_c:
                    return True

        relogio.tick(velocidade_jogo)

def rodar_jogo():
    fim_jogo = False

    x = round(largura / 2 / tamanho_quadrado) * tamanho_quadrado
    y = round(altura / 2 / tamanho_quadrado) * tamanho_quadrado

    velocidade_x = 0
    velocidade_y = 0

    tamanho_cobra = 1
    pixels = []

    comida_x, comida_y = gerar_comida(pixels)

    while not fim_jogo:
        tela.fill(preta)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                fim_jogo = True

            elif evento.type == pygame.KEYDOWN:
                velocidade_x, velocidade_y = selecionar_velocidade(evento.key, velocidade_x, velocidade_y)


        #Desenhar comida
        desenhar_comida (tamanho_quadrado, comida_x, comida_y)

        #atualizar posicao cobrinha
        x += velocidade_x
        y += velocidade_y

        #Verifica se a cobra bateu na parede
        if x < 0 or x >= largura or y < 0 or y >= altura:
            fim_jogo = True

        #Desenhar cobra
        pixels.append((x, y))
        if len(pixels) > tamanho_cobra:
            del pixels[0]

        #Verifica se a cobra bateu no próprio corpo (só quando ela já está em movimento)
        if velocidade_x != 0 or velocidade_y != 0:
            for pixel in pixels[:-1]:
                if pixel == (x, y):
                    fim_jogo = True

        desenhar_cobra(tamanho_quadrado, pixels)

        desenhar_pontuacao(tamanho_cobra - 1)

        #atualização da tela
        pygame.display.update()

        #Criar nova comida
        if x == comida_x and y == comida_y:
            tamanho_cobra += 1
            comida_x, comida_y = gerar_comida(pixels)

        relogio.tick(velocidade_jogo)

    return tamanho_cobra - 1


jogando = True
while jogando:
    pontuacao = rodar_jogo()
    jogando = tela_fim_de_jogo(pontuacao)

pygame.quit()
