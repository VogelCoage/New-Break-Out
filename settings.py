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
ROSA = (255, 105, 180)
MORADO = (150, 50, 255)

COLORES_LADRILLOS = {
    1: ROJO,
    2: MORADO,
    3: VERDE,
    4: AMARILLO,
    5: AZUL,
    6: ROSA
}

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
RUTA_FONDO = "assets/imgs/background.png"
RUTA_PELOTA = "assets/imgs/pelota.png"
RUTA_LADRILLOS = "assets/imgs/bloques.png"
RUTA_PALETA = "assets/imgs/paddle.png"
RUTA_CORAZON = "assets/imgs/corazon.png"

# Configuración del corazón
CORAZON_ANCHO = 30
CORAZON_ALTO = 30
CORAZON_ESPACIADO = 10

SPRITE_LADRILLO_ANCHO = 100
SPRITE_LADRILLO_ALTO = 30

# Estados del juego
ESTADO_MENU = "MENU"
ESTADO_JUGANDO = "JUGANDO"