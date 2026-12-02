import pygame
import sys

# 1. Inicialización
pygame.init()

# 2. Configuración de la pantalla (proporción 16:9)
# 1280px / 720px = 1.777... (16:9)

ANCHO = 1280
ALTO = 720

pantalla = pygame.display.set_mode((ANCHO, ALTO))

pygame.display.set_caption("New Break Out!")

# Reloj para controlar los FPS
clock = pygame.time.Clock()

# Bucle principal del juego
run = True
while run:
    # Gestión de eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            run = False

    # ---- Lógica del juego ----

    # ---- Dibujo ----
    pantalla.fill((0,0,0)) # Fondo negro para empezar

    # En esta sección dibujaremos la pelota, la paleta y los ladrillos


    # Actualizar pantalla
    pygame.display.flip()


    # Limitar el framerate a 60FPS
    clock.tick(60)

pygame.quit()
sys.exit()



