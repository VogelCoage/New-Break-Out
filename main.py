# ============================================================
# BREAKOUT CLONE - PASO 6.8: ESTELA DE LA PELOTA Y SALIDA CON ESC
# ============================================================
import pygame
import sys
import random

# 1. Inicialización
pygame.init()
pygame.mixer.init()

# 2. Configuración de la pantalla (proporción 16:9)
# 1280px / 720px = 1.777... (16:9)
ANCHO = 1280
ALTO = 720
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("New Break Out!")

# Reloj para controlar los FPS
clock = pygame.time.Clock()

# Fuentes para el texto de "Game Over"
fuente = pygame.font.Font(None, 48)
fuente_game_over = pygame.font.Font(None, 100)
fuente_menu = pygame.font.Font(None, 60)
fuente_victoria = pygame.font.Font(None, 80)

# Definición de colores
NEGRO = (0,0,0)
BLANCO = (255,255,255)
AZUL = (0,100,255)
ROJO = (255,50,50)
AMARILLO = (255,255,0)
VERDE = (50,255,50)

COLORES_LADRILLOS = {
    1: BLANCO,
    2: AZUL,
    3: VERDE,
    4: AMARILLO,
    5: ROJO
}

# ============================================================
# CARGA DE SONIDOS
# ============================================================
try:
    rebote_paleta = pygame.mixer.Sound("assets/sounds/rebote_paleta.wav")
    rebote_laterales = pygame.mixer.Sound("assets/sounds/rebote_laterales.wav")
    rebote_ladrillo = pygame.mixer.Sound("assets/sounds/rebote_ladrillo.wav")
    romper_ladrillo = pygame.mixer.Sound("assets/sounds/rompe_ladrillo.wav")
    perder_vida = pygame.mixer.Sound("assets/sounds/perder_vida.mp3")
    game_over = pygame.mixer.Sound("assets/sounds/game_over.mp3")

    #Ajuste de volumen
    rebote_paleta.set_volume(1.0)
    rebote_laterales.set_volume(1.0)
    rebote_ladrillo.set_volume(1.0)
    romper_ladrillo.set_volume(1.0)
    perder_vida.set_volume(1.0)
    game_over.set_volume(1.0)

    pygame.mixer.music.load("assets/sounds/background_theme.mp3")
    pygame.mixer.music.set_volume(0.2)

except pygame.error as e:
    print(f"Error al cargar sonidos: {e}")
    rebote_paleta = rebote_laterales = rebote_ladrillo = romper_ladrillo = perder_vida = game_over = None

# ============================================================
# CARGAR IMAGEN DE PORTADA
# ============================================================

try:
    imagen_portada = pygame.image.load("assets/imgs/new_break_out_portada.png").convert()
    imagen_portada = pygame.transform.scale(imagen_portada, (ANCHO, ALTO))
except FileNotFoundError:
    print("Aviso: No se encontró el archivo, usando imagen de prueba")
    imagen_portada = pygame.Surface((ANCHO, ALTO))
    imagen_portada.fill((30,30,30))

# ============================================================
# VARIABLES DE ESTADO DEL JUEGO
# ============================================================
estado_juego = "MENU" # MENU - JUGANDO
vidas = 5
juego_terminado = False
victoria = False

# ============================================================
# PALETA (PADDLE)
# ============================================================
PALETA_ANCHO = 150
PALETA_ALTO = 20

# Creamos la paleta a partir de un rectángulo
paleta_rect = pygame.Rect(
    (ANCHO // 2) - (PALETA_ANCHO // 2),
    ALTO - 50,
    PALETA_ANCHO,
    PALETA_ALTO
)

PALETA_VELOCIDAD = 8

# ============================================================
# PELOTA
# ============================================================
PELOTA_RADIO = 15

# Creamos la pelota a partir de un rectángulo
pelota_rect = pygame.Rect(
    (ANCHO // 2) - PELOTA_RADIO,
    (ALTO // 2) - PELOTA_RADIO,
    PELOTA_RADIO * 2,
    PELOTA_RADIO * 2
)

PELOTA_VELOCIDAD_X = 7
PELOTA_VELOCIDAD_Y = 7

# Estado de la pelota
pelota_en_movimiento = False

# ============================================================
# LADRILLOS
# ============================================================
LADRILLO_ANCHO = 100
LADRILLO_ALTO = 30

# Separación entre ladrillos
MARGEN = 10

# Lista vacía
ladrillos = []

FILAS = 5
COLUMNAS = 10

# Calculamos el espacio a ocupar
espacio_total_ancho = (COLUMNAS * LADRILLO_ANCHO) + ((COLUMNAS - 1) * MARGEN)
inicio_x = (ANCHO - espacio_total_ancho) // 2
inicio_y = 60

# Ciclo anidado para la creación de ladrillos
for fila in range(FILAS):
    for columna in range(COLUMNAS):
        x = inicio_x + columna * (LADRILLO_ANCHO + MARGEN)
        y = inicio_y + fila * (LADRILLO_ALTO + MARGEN)

        # Definimos las vidas y color de cada ladrillo
        vida_inicial = 5 - fila

        # Convertimos la variable a diccionario para que persista el color
        nuevo_ladrillo = {
            "rect": pygame.Rect(x, y, LADRILLO_ANCHO, LADRILLO_ALTO),
            "vida": vida_inicial
        }

        ladrillos.append(nuevo_ladrillo)

# ============================================================
# SISTEMA DE PARTÍCULAS
# ============================================================
particulas = []
estela_particulas = []

def crear_particulas(x, y, color):
    for _ in range(15):
        particula = {
            "x": x,
            "y": y,
            "vel_x": random.uniform(-6, 6),
            "vel_y": random.uniform(-8, 2),
            "color": color,
            "tiempo_vida": random.randint(20, 40) # número de frames que estará viva la partícula
        }
        particulas.append(particula)

def crear_estela(x, y):
    estela = {
        "x": x,
        "y": y,
        "tiempo_vida": 30,
        "tiempo_max": 30
    }
    estela_particulas.append(estela)

# ============================================================
# FUNCIÓN PARA REINICIAR EL JUEGO
# ============================================================
def reiniciar_juego():
    global vidas, juego_terminado, pelota_en_movimiento, ladrillos, particulas
    global PELOTA_VELOCIDAD_X, PELOTA_VELOCIDAD_Y, victoria

    vidas = 5
    juego_terminado = False
    victoria = False
    pelota_en_movimiento = False
    PELOTA_VELOCIDAD_X = 7
    PELOTA_VELOCIDAD_Y = 7
    paleta_rect.centerx = ANCHO // 2
    pelota_rect.center = (ANCHO // 2, ALTO // 2)
    particulas.clear()
    estela_particulas.clear()
    ladrillos.clear()

    espacio_total_ancho = (COLUMNAS * LADRILLO_ANCHO) + ((COLUMNAS - 1) * MARGEN)
    inicio_x = (ANCHO - espacio_total_ancho) // 2
    inicio_y = 60

    for fila in range(FILAS):
        for columna in range(COLUMNAS):
            x = inicio_x + columna * (LADRILLO_ANCHO + MARGEN)
            y = inicio_y + fila * (LADRILLO_ALTO + MARGEN)
            vida_inicial = 5 - fila
            nuevo_ladrillo = {
                "rect": pygame.Rect(x, y, LADRILLO_ANCHO, LADRILLO_ALTO),
                "vida": vida_inicial
            }
            ladrillos.append(nuevo_ladrillo)

# ============================================================
# BUCLE PRINCIPAL
# ============================================================
run = True
while run:

    if not pygame.mixer.music.get_busy():
        pygame.mixer.music.play(-1)
    # Gestión de eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            run = False

        # Lógica del menú
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                run = False

            if estado_juego == "MENU":
                if evento.key == pygame.K_SPACE:
                    reiniciar_juego()
                    estado_juego = "JUGANDO"

            # Lógica del juego
            elif estado_juego == "JUGANDO":
                if evento.key == pygame.K_SPACE and not pelota_en_movimiento and not juego_terminado and not victoria:
                    pelota_en_movimiento = True

                    # Movimiento inicial aleatorio
                    direccion_x = random.choice([1, -1])

                    PELOTA_VELOCIDAD_X = 7 * direccion_x
                    PELOTA_VELOCIDAD_Y = 7

                #Reiniciar desde el game over o la victoria
                if (juego_terminado or victoria) and evento.key == pygame.K_r:
                    reiniciar_juego()
                    if not pygame.mixer.music.get_busy():
                        pygame.mixer.music.play(-1)

    # ========================================================
    # PANTALLA DEL MENU
    # ========================================================
    if estado_juego == "MENU":
        pantalla.blit(imagen_portada, (0,0))
        # Texto parpadeante
        if pygame.time.get_ticks() % 1000 < 600:
            texto_inicio = fuente_menu.render("Presiona ESPACIO para jugar!", True, BLANCO)
            rect_texto = texto_inicio.get_rect(center = (ANCHO // 2, ALTO - 150))
            pantalla.blit(texto_inicio, rect_texto)

    # ========================================================
    # PANTALLA DE JUEGO
    # ========================================================
    elif estado_juego == "JUGANDO":
        pantalla.fill(NEGRO) # Fondo negro para empezar
        if not juego_terminado and not victoria:

            # Movimiento de la paleta
            teclas = pygame.key.get_pressed()

            if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
                paleta_rect.x -= PALETA_VELOCIDAD

                if paleta_rect.left < 0:
                    paleta_rect.left = 0

            if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
                paleta_rect.x += PALETA_VELOCIDAD

                if paleta_rect.right > ANCHO:
                    paleta_rect.right = ANCHO

            # --- Comportamiento según el estado de la pelota ---
            if not pelota_en_movimiento:
                pelota_rect.centerx = ANCHO // 2
                pelota_rect.centery = ALTO // 2

            else:
                crear_estela(pelota_rect.centerx, pelota_rect.centery)
                # --- Movimiento de la pelota ---
                pelota_rect.x += PELOTA_VELOCIDAD_X
                pelota_rect.y += PELOTA_VELOCIDAD_Y

                # --- Rebote en las paredes laterales ---
                if pelota_rect.left <= 0 or pelota_rect.right >= ANCHO:
                    PELOTA_VELOCIDAD_X *= -1
                    if rebote_laterales:
                        rebote_laterales.play()

                # --- Rebote en el techo ---
                if pelota_rect.top <= 0:
                    PELOTA_VELOCIDAD_Y *= -1
                    if rebote_laterales:
                        rebote_laterales.play()

                # --- Rebote en la paleta ---
                if pelota_rect.colliderect(paleta_rect) and PELOTA_VELOCIDAD_Y > 0:
                    PELOTA_VELOCIDAD_Y *= -1
                    if rebote_paleta:
                        rebote_paleta.play()

                    pelota_rect.bottom = paleta_rect.top

                # --- Colisión con los ladrillos ---
                for ladrillo in ladrillos[:]:
                    if pelota_rect.colliderect(ladrillo["rect"]):

                        color_del_ladrillo = COLORES_LADRILLOS[ladrillo["vida"]]
                        if rebote_ladrillo:
                            rebote_ladrillo.play()

                        ladrillo["vida"] -= 1

                        if ladrillo["vida"] <= 0:
                            centro_x = ladrillo["rect"].centerx
                            centro_y = ladrillo["rect"].centery
                            if romper_ladrillo:
                                romper_ladrillo.play()
                            # Llamado a la función
                            crear_particulas(centro_x, centro_y, color_del_ladrillo)

                            ladrillos.remove(ladrillo)

                        superposicion_x = min(pelota_rect.right, ladrillo["rect"].right) - max(pelota_rect.left, ladrillo["rect"].left)
                        superposicion_y = min(pelota_rect.bottom, ladrillo["rect"].bottom) - max(pelota_rect.top, ladrillo["rect"].top)

                        if superposicion_x < superposicion_y:
                            PELOTA_VELOCIDAD_X *= -1
                            if PELOTA_VELOCIDAD_X > 0:
                                pelota_rect.left = ladrillo["rect"].right
                            else:
                                pelota_rect.right = ladrillo["rect"].left
                        else:
                            PELOTA_VELOCIDAD_Y *= -1
                            if PELOTA_VELOCIDAD_Y > 0:
                                pelota_rect.top = ladrillo["rect"].bottom
                            else:
                                pelota_rect.bottom = ladrillo["rect"].top

                        break

                # En caso de caer al vacío
                if pelota_rect.top > ALTO:
                    vidas -= 1
                    if perder_vida:
                        perder_vida.play()
                    if vidas > 0:
                        pelota_rect.center = (ANCHO // 2, ALTO // 2)
                        pelota_en_movimiento = False
                    else:
                        if game_over:
                            game_over.play()
                        pygame.mixer.music.stop()
                        juego_terminado = True
                        pelota_en_movimiento = False

                # Comprobar condición de victoria
                if len(ladrillos) == 0:
                    victoria = True
                    pygame.mixer.music.stop()

            # ========================================================
            # ACTUALIZACIÓN DE LAS PARTÍCULAS
            # ========================================================

            for p in particulas[:]:
                p["x"] += p["vel_x"]
                p["y"] += p["vel_y"]

                p["vel_y"] += 0.5

                p["tiempo_vida"] -= 1

                if p["tiempo_vida"] <= 0:
                    particulas.remove(p)

            for e in estela_particulas[:]:
                e["tiempo_vida"] -= 1
                if e["tiempo_vida"] <= 0:
                    estela_particulas.remove(e)

        # ---- Dibujo ----
        

        # En esta sección dibujaremos la pelota, la paleta y los ladrillos

        # Dibujamos los ladrillos en base a la lista
        for ladrillo in ladrillos:
            color_actual = COLORES_LADRILLOS[ladrillo["vida"]]
            pygame.draw.rect(pantalla, color_actual, ladrillo["rect"])
            pygame.draw.rect(pantalla, NEGRO, ladrillo["rect"], 2)

        # Dibujamos las partículas
        for p in particulas:
            pygame.draw.rect(pantalla, p["color"], (p["x"], p["y"], 4, 4))

        for e in estela_particulas:
            proporcion = e["tiempo_vida"] / e["tiempo_max"]
            radio_actual = max(1, int((PELOTA_RADIO * 0.9) * proporcion))
            r = 255
            g = int(50 + (255 - 50) * (1 - proporcion))
            b = int(50 + (255 - 50) * (1 - proporcion))

            alpha_actual = int(255 * proporcion)

            tamanio = radio_actual * 2
            superficie_estela = pygame.Surface((tamanio, tamanio), pygame.SRCALPHA)

            pygame.draw.circle(superficie_estela, (r,g,b), (radio_actual, radio_actual), radio_actual)
            superficie_estela.set_alpha(alpha_actual)
            pantalla.blit(superficie_estela, (int(e["x"] - radio_actual), int(e["y"] - radio_actual)))


        #Dibujamos la paleta
        pygame.draw.rect(pantalla, AZUL, paleta_rect)

        # Dibujamos la pelota
        pygame.draw.circle(pantalla, ROJO, pelota_rect.center, PELOTA_RADIO)

        # Dibujamos el contador de vidas en la esquina superior izquierda
        texto_vidas = fuente.render(f"Vidas: {vidas}", True, BLANCO)

        pantalla.blit(texto_vidas, (20,20))

        # Mensaje de game over
        if juego_terminado:
            texto_game_over = fuente_game_over.render("GAME OVER", True, ROJO)
            rect_texto = texto_game_over.get_rect(center = (ANCHO // 2, ALTO // 2 - 50))
            pantalla.blit(texto_game_over, rect_texto)

            texto_reiniciar = fuente.render("Presiona 'R' para volver a jugar", True, BLANCO)
            rect_reiniciar = texto_reiniciar.get_rect(center = (ANCHO // 2, ALTO // 2 + 50))
            pantalla.blit(texto_reiniciar, rect_reiniciar)

        # Mensaje de victoria
        if victoria:
            texto_victoria = fuente_victoria.render("HAS GANADO!!!", True, VERDE)
            rect_victoria = texto_victoria.get_rect(center = (ANCHO // 2, ALTO // 2 - 50))
            pantalla.blit(texto_victoria, rect_victoria)

            texto_reiniciar = fuente.render("Presiona 'R' para volver a jugar", True, BLANCO)
            rect_reiniciar = texto_reiniciar.get_rect(center = (ANCHO // 2, ALTO // 2 + 50))
            pantalla.blit(texto_reiniciar, rect_reiniciar)

    # Actualizar pantalla
    pygame.display.flip()


    # Limitar el framerate a 60FPS
    clock.tick(60)

pygame.quit()
sys.exit()



