# ============================================================
# CONFIGURACIÓN GENERAL DEL JUEGO
# ============================================================

# Pantalla
# 2. Configuración de la pantalla (proporción 16:9)
# 1280px / 720px = 1.777... (16:9)
ANCHO = 1280
ALTO = 720
FPS = 60
TITULO = "New Break Out!"

# Colores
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

# Paleta
PALETA_ANCHO = 150
PALETA_ALTO = 20
PALETA_VELOCIDAD = 8

# Pelota
PELOTA_RADIO = 15
PELOTA_VELOCIDAD_X = 7
PELOTA_VELOCIDAD_Y = 7
ESTELA_VIDA = 30

# Ladrillos
LADRILLO_ANCHO = 100
LADRILLO_ALTO = 30
MARGEN = 10
FILAS = 5
COLUMNAS = 10

# Estados del juego
ESTADO_MENU = "MENU"
ESTADO_JUGANDO = "JUGANDO"