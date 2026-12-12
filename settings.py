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
ROJO = (255,50,50)
VERDE = (50,255,50)
CYAN = (10, 150, 255)
AZUL_MARINO = (0, 30, 255)
NARANJA = (255, 150, 0)
AMARILLO = (255,255,0)
ROSA_OSCURO = (255, 50, 90)
MORADO = (150, 50, 255)
VERDE_OSCURO = (10, 255, 10)
ROSA = (255, 105, 180)
AZUL = (0,100,255)
MAGENTA = (255, 50, 200)
MARRON = (50, 50, 0)
ROJO_OSCURO = (255, 0, 0)

COLORES_LADRILLOS = {
    1: ROJO,
    2: VERDE,
    3: CYAN,
    4: AZUL_MARINO,
    5: NARANJA,
    6: AMARILLO,
    7: ROSA_OSCURO,
    8: MORADO,
    9: VERDE_OSCURO,
    10: ROSA,
    11: AZUL,
    12: MAGENTA,
    13: MARRON,
    14: ROJO_OSCURO
}

NIVEL_MAX = 5

ESCALA = 0.75

# Paleta (Original: 150 x 20)
PALETA_ANCHO = int(150 * ESCALA)
PALETA_ALTO = int(30 * ESCALA)
PALETA_VELOCIDAD = int(8 * ESCALA)
 
# Pelota (Original: radio = 15)
PELOTA_RADIO = int(15 * ESCALA)
PELOTA_VELOCIDAD_X = int(7 * ESCALA)
PELOTA_VELOCIDAD_Y = int(7 * ESCALA)
ESTELA_VIDA = 30

# Ladrillos (Original: 100 x 30)
LADRILLO_ANCHO = int(100 * ESCALA)
LADRILLO_ALTO = int(30 * ESCALA)
MARGEN = int(10 * ESCALA)
FILAS = 6
COLUMNAS = 14

# ============================================================
# RUTAS DE IMÁGENES Y SPRITESHEET
# ============================================================
RUTA_FONDO = "assets/imgs/background2.png"
RUTA_PELOTA = "assets/imgs/pelota.png"
RUTA_LADRILLOS = "assets/imgs/bloques.png"
RUTA_PALETA = "assets/imgs/paddle.png"
RUTA_CORAZON = "assets/imgs/corazon.png"
RUTA_HALO = "assets/imgs/halo.png"

# Configuración del corazón
CORAZON_ANCHO = 30
CORAZON_ALTO = 30
CORAZON_ESPACIADO = 10

SPRITE_LADRILLO_ANCHO = 100
SPRITE_LADRILLO_ALTO = 30

# Estados del juego
ESTADO_MENU = "MENU"
ESTADO_JUGANDO = "JUGANDO"

# ============================================================
# PLANTILLAS DE NIVELES (Matrices)
# 0 = Espacio vacío, 1-14 = Vida/Color del ladrillo
# ============================================================

# Nivel 1: Patrón básico de mezcla (6 colores)
NIVEL_1 = [
    [6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6],
    [4, 4, 3, 2, 3, 4, 4, 4, 4, 3, 2, 3, 4, 4],
    [2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2],
    [1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1],
    [1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] 
]

# Nivel 2: Pirámide (Añade colores 7 y 8)
NIVEL_2 = [
    [0, 0, 0, 0, 0, 8, 8, 8, 8, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 7, 7, 7, 7, 7, 7, 0, 0, 0, 0],
    [0, 0, 0, 6, 6, 6, 6, 6, 6, 6, 6, 0, 0, 0],
    [0, 0, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 0, 0],
    [0, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 0],
    [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]
]

# Nivel 3: Tablero de ajedrez con refuerzos (Añade 9 y 10)
NIVEL_3 = [
    [10, 1, 10, 1, 10, 1, 10, 10, 1, 10, 1, 10, 1, 10],
    [1, 9, 1, 9, 1, 9, 1, 1, 9, 1, 9, 1, 9, 1],
    [10, 1, 10, 1, 10, 1, 10, 10, 1, 10, 1, 10, 1, 10],
    [1, 9, 1, 9, 1, 9, 1, 1, 9, 1, 9, 1, 9, 1],
    [8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8],
    [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
]

# Nivel 4: Corazón y muros (Añade 11 y 12)
NIVEL_4 = [
    [0, 12, 12, 0, 12, 12, 0, 0, 12, 12, 0, 12, 12, 0],
    [12, 11, 11, 12, 11, 11, 12, 12, 11, 11, 12, 11, 11, 12],
    [12, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11, 12],
    [0, 12, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11, 12, 0],
    [0, 0, 12, 11, 11, 11, 11, 11, 11, 11, 11, 12, 0, 0],
    [0, 0, 0, 12, 12, 12, 12, 12, 12, 12, 12, 12, 0, 0]
]

# Nivel 5: El jefe final (Añade 13 y 14)
NIVEL_5 = [
    [14, 13, 14, 13, 14, 13, 14, 14, 13, 14, 13, 14, 13, 14],
    [13, 14, 13, 14, 13, 14, 13, 13, 14, 13, 14, 13, 14, 13],
    [14, 13, 14, 13, 14, 13, 14, 14, 13, 14, 13, 14, 13, 14],
    [13, 14, 13, 14, 13, 14, 13, 13, 14, 13, 14, 13, 14, 13],
    [12, 11, 12, 11, 12, 11, 12, 12, 11, 12, 11, 12, 11, 12],
    [10, 9, 10, 9, 10, 9, 10, 10, 9, 10, 9, 10, 9, 10]
]