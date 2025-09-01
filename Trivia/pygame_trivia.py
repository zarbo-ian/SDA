import pygame
import random
from Read_csv import preguntas

NUM_PREGUNTAS = 3 #Cambiar nro preguntas aquí

# Inicializar Pygame
pygame.init()
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
pygame.display.set_caption("Trivia Visual")

# Colores
COLOR_BG = (30, 30, 60)
COLOR_BOTON = (70, 130, 180)
COLOR_TEXTO = (255, 255, 255)
COLOR_CORRECTO = (50, 200, 100)
COLOR_INCORRECTO = (200, 50, 50)

# Fuente
fuente_pregunta = pygame.font.SysFont(None, 36)
fuente_opcion = pygame.font.SysFont(None, 30)

def mostrar_pantalla_inicio():
    esperando = True

    # Crear botón
    ancho = 250
    alto = 70
    x = WIDTH // 2 - ancho // 2
    y = HEIGHT // 2
    boton_comenzar = pygame.Rect(x, y, ancho, alto)

    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                if boton_comenzar.collidepoint(pygame.mouse.get_pos()):
                    esperando = False

        screen.fill(COLOR_BG)

        # Título
        titulo = fuente_pregunta.render("Bienvenido a la Trivia", True, COLOR_TEXTO)
        screen.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, HEIGHT // 2 - 150))

        # Botón
        pygame.draw.rect(screen, COLOR_BOTON, boton_comenzar, border_radius=10)
        texto_boton = fuente_opcion.render("Comenzar", True, COLOR_TEXTO)
        screen.blit(texto_boton, (x + ancho // 2 - texto_boton.get_width() // 2,
                                  y + alto // 2 - texto_boton.get_height() // 2))

        pygame.display.flip()
        pygame.time.Clock().tick(60)

mostrar_pantalla_inicio()

def crear_botones(opciones):
    botones = []
    ancho = WIDTH * 0.6  # 60% del ancho de pantalla
    alto = 60
    espacio_vertical = 20
    total_alto = len(opciones) * (alto + espacio_vertical) - espacio_vertical
    y_inicial = HEIGHT // 2 - total_alto // 2  # Centrado vertical

    for i, texto in enumerate(opciones):
        x = WIDTH // 2 - ancho // 2  # Centrado horizontal
        y = y_inicial + i * (alto + espacio_vertical)
        rect = pygame.Rect(x, y, int(ancho), alto)
        botones.append((rect, texto))
    return botones


def cargar_pregunta():
    actual = preguntas[indice_pregunta]
    enunciado = actual[0]
    correcta = actual[1]
    opciones_mezcladas = actual[1:]  # Correcta + incorrectas
    random.shuffle(opciones_mezcladas)
    botones = crear_botones(opciones_mezcladas)
    return enunciado, correcta, botones

# Preguntas
random.shuffle(preguntas)
preguntas = preguntas[:NUM_PREGUNTAS]
indice_pregunta = 0
enunciado, correcta, botones = cargar_pregunta()


# Dibujar pantalla
def dibujar_pantalla(pregunta, opciones, seleccion=None, correcta=None):
    screen.fill(COLOR_BG)
    # Pregunta
    texto_render = fuente_pregunta.render(pregunta, True, COLOR_TEXTO)
    screen.blit(texto_render, (WIDTH // 2 - texto_render.get_width() // 2, 100))

    # Botones
    for i, (rect, texto) in enumerate(opciones):
        color = COLOR_BOTON
        if seleccion is not None:
            if texto == correcta:
                color = COLOR_CORRECTO
            elif texto == seleccion:
                color = COLOR_INCORRECTO
        pygame.draw.rect(screen, color, rect, border_radius=10)
        texto_opcion = fuente_opcion.render(texto, True, COLOR_TEXTO)
        screen.blit(texto_opcion, (rect.x + 10, rect.y + 15))

    pygame.display.flip()

puntaje = 0

# Lógica principal
clock = pygame.time.Clock()
corriendo = True
seleccion = None
esperando = False
tiempo_respuesta = 0

while corriendo and indice_pregunta < len(preguntas):
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False
        elif evento.type == pygame.MOUSEBUTTONDOWN and not esperando:
            mouse_pos = pygame.mouse.get_pos()
            for rect, texto in botones:
                if rect.collidepoint(mouse_pos):
                    seleccion = texto
                    esperando = True
                    tiempo_respuesta = pygame.time.get_ticks()
                    if texto == correcta:
                        puntaje += 1


    # Obtener pregunta actual
    if not esperando and seleccion is None:
        pass

    if esperando and pygame.time.get_ticks() - tiempo_respuesta > 1500:
        indice_pregunta += 1
        if indice_pregunta < len(preguntas):
            enunciado, correcta, botones = cargar_pregunta()
        seleccion = None
        esperando = False


    dibujar_pantalla(enunciado, botones, seleccion, correcta if esperando else None)

    # Esperar 1.5 segundos tras responder
    if esperando and pygame.time.get_ticks() - tiempo_respuesta > 1500:
        indice_pregunta += 1
        seleccion = None
        esperando = False

    clock.tick(60)

# Final
screen.fill(COLOR_BG)
fin = fuente_pregunta.render("¡Trivia completada!", True, COLOR_TEXTO)
score_text = fuente_pregunta.render(f"Puntaje: {puntaje} / {len(preguntas)}", True, COLOR_TEXTO)

# Mostrar centrado
screen.blit(fin, (WIDTH // 2 - fin.get_width() // 2, HEIGHT // 2 - 40))
screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, HEIGHT // 2 + 10))
pygame.display.flip()
pygame.time.wait(4000)

pygame.quit()
