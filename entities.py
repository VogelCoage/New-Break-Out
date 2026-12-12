import pygame
import random
import math
import settings as cfg

# ============================================================
# CLASE PARTÍCULA (Para la estela de la pelota)
# ============================================================
class Estela:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.tiempo_vida = cfg.ESTELA_VIDA
        self.tiempo_max = cfg.ESTELA_VIDA

    def actualizar(self):
        self.tiempo_vida -= 1
        return self.tiempo_vida > 0

    def dibujar(self, pantalla):
        proporcion = self.tiempo_vida / self.tiempo_max
        radio_actual = max(1, int((cfg.PELOTA_RADIO * 0.9) *  proporcion))

        r = 255
        g = int(50 + (255 - 50) * (1 - proporcion))
        b = int(50 + (255 - 50) * (1 - proporcion))
        alpha = int(255 * proporcion)

        tamanio = radio_actual * 2
        superficie = pygame.Surface((tamanio, tamanio), pygame.SRCALPHA)
        pygame.draw.circle(superficie, (r,g,b), (radio_actual, radio_actual), radio_actual)

        superficie.set_alpha(alpha)
        pantalla.blit(superficie, (int(self.x - radio_actual), int(self.y - radio_actual)))

# ============================================================
# CLASE PARTÍCULA (Para los escombros de ladrillo)
# ============================================================

class Particula:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color

        # Movimiento aleatorio explosivo
        self.vel_x = random.uniform(-5, 5)
        self.vel_y = random.uniform(-12, -8)

        self.tamanio_inicial = random.randint(4, 8)
        self.tiempo_vida = random.randint(60, 100)
        self.tiempo_max = self.tiempo_vida

        self.angulo = random.uniform(15, 360)
        self.vel_angulo = random.uniform(-10, 10)

    def actualizar(self):
        # Física de la partícula
        self.x += self.vel_x
        self.y += self.vel_y
        self.vel_y += 0.6 # gravedad
        self.vel_x *= 0.97

        self.angulo += self.vel_angulo

        # Reducir tiempo de vida
        self.tiempo_vida -= 1
        return self.tiempo_vida > 0

    def dibujar(self, pantalla):
        # Calculamos qué tan "vieja" es la partícula (de 1.0 a 0.0)
        proporcion = self.tiempo_vida / self.tiempo_max

        # El tamaño se encoge proporcionalmente
        tamanio_actual = max(1, int(self.tamanio_inicial * proporcion))

        superficie = pygame.Surface((tamanio_actual, tamanio_actual), pygame.SRCALPHA)
        superficie.fill(self.color)
        superficie_rotada = pygame.transform.rotate(superficie, self.angulo)
        rect_rotado = superficie_rotada.get_rect(center = (int(self.x), int(self.y)))
        #pygame.draw.rect(pantalla, self.color, (int(self.x), int(self.y), tamanio_actual, tamanio_actual))
        pantalla.blit(superficie_rotada, rect_rotado)

# ============================================================
# CLASE BRILLO (Partículas radiales para el ladrillo especial)
# ============================================================
class Brillo:
    def __init__(self, x , y):
        self.x = x
        self.y = y
        self.angulo = random.uniform(0, 6.28) # Ángulo aleatorio (2pi)
        self.velocidad = random.uniform(0.5, 3.5)
        self.tiempo_vida = random.randint(40, 70)
        self.tiempo_max = self.tiempo_vida

    def actualizar(self):
        self.x += math.cos(self.angulo) * self.velocidad
        self.y += math.sin(self.angulo) * self.velocidad
        self.tiempo_vida -= 1
        return self.tiempo_vida > 0

    def dibujar(self, pantalla):
        proporcion = self.tiempo_vida / self.tiempo_max
        radio = max(2, int(6 * proporcion))
        alpha = int(255 * proporcion)

        superficie = pygame.Surface((radio, radio), pygame.SRCALPHA)

        pygame.draw.circle(superficie, (255, 255, 255, alpha), (radio, radio), radio)
        pygame.draw.circle(superficie, (255, 255, 0, alpha), (radio, radio), radio)
        pantalla.blit(superficie, (int(self.x - radio), int(self.y - radio)))

# ============================================================
# CLASE ITEM VIDA (El corazón que cae)
# ============================================================
class ItemVida:
    def __init__(self, x, y, imagen):
        self.rect = pygame.Rect(x, y, cfg.CORAZON_ANCHO, cfg.CORAZON_ALTO)
        self.velocidad_y = 2 # Cae lentamente
        self.imagen = pygame.transform.scale(imagen, (self.rect.width, self.rect.height)) if imagen else None

    def actualizar(self):
        self.rect.y += self.velocidad_y
        # Devuelve True si el corazón salió por debajo de la pantalla
        return self.rect.top > cfg.ALTO

    def dibujar(self, pantalla):
        # Efecto parpadeante usando el tiempo del juego
        if pygame.time.get_ticks() % 500 < 250:
            if self.imagen:
                pantalla.blit(self.imagen, self.rect)
            else:
                pygame.draw.rect(pantalla, cfg.ROJO, self.rect)



# ============================================================
# CLASE CORAZÓN (Para las vidas)
# ============================================================
class Corazon:
    def __init__(self, x, y, imagen):
        self.rect = pygame.Rect(x, y, cfg.CORAZON_ANCHO, cfg.CORAZON_ALTO)

        if imagen:
            self.imagen = pygame.transform.scale(imagen, (self.rect.width, self.rect.height))
        else:
            self.imagen = None

    def dibujar(self, pantalla):
        if self.imagen:
            pantalla.blit(self.imagen, self.rect)
        else:
            pygame.draw.rect(pantalla, cfg.ROJO, self.rect)


# ============================================================
# CLASE PALETA (Paddle)
# ============================================================
class Paleta:
    def __init__(self):
        self.rect = pygame.Rect(
            (cfg.ANCHO // 2) - (cfg.PALETA_ANCHO // 2),
            cfg.ALTO - 50,
            cfg.PALETA_ANCHO,
            cfg.PALETA_ALTO
        )
        self.velocidad = cfg.PALETA_VELOCIDAD

        try:
            self.imagen = pygame.image.load(cfg.RUTA_PALETA).convert_alpha()
            self.imagen = pygame.transform.scale(self.imagen, (self.rect.width, self.rect.height))
        except Exception as e:
            print(f"Error al cargar la imagen de la paleta: {e}")
            self.imagen = None

    def mover(self, teclas):
        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            self.rect.x -= self.velocidad
            if self.rect.left < 0:
                self.rect.left = 0
        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            self.rect.x += self.velocidad
            if self.rect.right > cfg.ANCHO:
                self.rect.right = cfg.ANCHO

    def dibujar(self, pantalla):
        if self.imagen:
            pantalla.blit(self.imagen, self.rect)
        else:
            pygame.draw.rect(pantalla, cfg.AZUL, self.rect)

# ============================================================
# CLASE PELOTA
# ============================================================
class Pelota:
    def __init__(self):
        self.rect = pygame.Rect(
            (cfg.ANCHO // 2) - cfg.PELOTA_RADIO,
            (cfg.ALTO // 2) - cfg.PELOTA_RADIO,
            cfg.PELOTA_RADIO * 2,
            cfg.PELOTA_RADIO * 2
        )
        self.vel_x = 0
        self.vel_y = 0
        self.en_movimiento = False
        self.estelas = []

        # Cargar imagen de la pelota
        try:
            self.imagen = pygame.image.load(cfg.RUTA_PELOTA).convert_alpha()
            self.imagen = pygame.transform.scale(self.imagen, (self.rect.width, self.rect.height))
        except Exception as e:
            print(f"Error cargando la imagen de la pelota: {e}")
            self.imagen = None

    def lanzar(self):
        self.en_movimiento = True
        direccion = random.choice([1, -1])
        self.vel_x = cfg.PELOTA_VELOCIDAD_X * direccion
        self.vel_y = cfg.PELOTA_VELOCIDAD_Y

    def reiniciar(self):
        self.rect.center = (cfg.ANCHO // 2, cfg.ALTO // 2)
        self.en_movimiento = False
        self.estelas.clear()

    def mover(self, paleta_rect, ladrillos, sonidos):
        # Generar estela si está en movimiento
        if self.en_movimiento:
            self.estelas.append(Estela(self.rect.centerx, self.rect.centery))

        # Actualizar estelas
        for e in self.estelas[:]:
            if not e.actualizar():
                self.estelas.remove(e)

        if not self.en_movimiento:
            self.rect.centerx = cfg.ANCHO // 2
            self.rect.centery = cfg.ALTO // 2
            return None

        if self.vel_x == 0:
            self.vel_x = random.choice(-2, 2)

        # Mover
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y

        # Rebotes
        if self.rect.left <= 0 or self.rect.right >= cfg.ANCHO:
            self.vel_x *= -1
            if sonidos.get('pared'): sonidos['pared'].play()

        if self.rect.top <= 0:
            self.vel_y *= -1
            if sonidos.get('pared'): sonidos['pared'].play()

        if self.rect.colliderect(paleta_rect) and self.vel_y > 0:
            # Calculamos el punto de impacto relativo al centro de la paleta
            # Si el centro de la pelota está exactamente en el centro de la paleta, el impacto es 0
            # Si golpea a la izquierda, el impacto es negativo. Si es a la derecha, positivo.
            impacto_x = self.rect.centerx - paleta_rect.centerx

            tercio_paleta = paleta_rect.width // 3

            # La pelota siempre rebota hacia arriba al golpear la paleta
            self.vel_y *= -1

            # Lógica de rebote según el tercio
            # Si el impacto es menor al tercio negativo (golpeó la esquina izquierda)
            if impacto_x < -tercio_paleta:
                self.vel_x = -abs(self.vel_x) # Rebote en X para sacarla hacia la izquierda

            # Si el impacto es mayor al tercio positivo (golpeó la esquina derecha)
            elif impacto_x > tercio_paleta:
                self.vel_x = abs(self.vel_x) # Rebote en X para sacarla hacia la derecha



            # --- NUEVO: ANTI-BUCLE VERTICAL ---
            # Si la velocidad en X es muy pequeña (casi 0), significa que la pelota
            # va en línea recta. Le damos un pequeño empujón para evitar el bucle.
            if abs(self.vel_x) < 2:
                # Si el impacto fue a la izquierda del centro, la mandamos a la izquierda, si no, a la derecha
                if impacto_x < 0:
                    self.vel_x = -3 # Un empujón hacia la izquierda
                else:
                    self.vel_x = 3  # Un empujón hacia la derecha

            self.rect.bottom = paleta_rect.top
                
            if sonidos.get('paleta'): sonidos['paleta'].play()
            

        # Colisión con ladrillos
        for ladrillo in ladrillos[:]:
            if self.rect.colliderect(ladrillo.rect):
                color_del_ladrillo = cfg.COLORES_LADRILLOS[ladrillo.vida]
                if sonidos.get('golpe'): sonidos['golpe'].play()

                ladrillo.vida -= 1

                ladrillo.actualizar_imagen()

                # Si el ladrillo se rompe
                if ladrillo.vida <= 0:
                    if sonidos.get('romper'): sonidos['romper'].play()
                    
                    # 1. Guardamos los datos del centro y el color
                    #centro_roto = (ladrillo.rect.centerx, ladrillo.rect.centery, color_del_ladrillo)
                    # 2. Eliminamos el ladrillo de la lista
                    ladrillos.remove(ladrillo)
                    
                    # 3. Hacemos que la pelota rebote antes de salir
                    self.vel_y *= -1 # Rebote vertical simple para evitar que se quede atascada
                    
                    # 4. Retornamos los datos INMEDIATAMENTE
                    return ladrillo 

                # Lógica de rebote (Superposición) SOLO si el ladrillo no se rompió
                else:
                    superposicion_x = min(self.rect.right, ladrillo.rect.right) - max(self.rect.left, ladrillo.rect.left)
                    superposicion_y = min(self.rect.bottom, ladrillo.rect.bottom) - max(self.rect.top, ladrillo.rect.top)

                    if superposicion_x < superposicion_y:
                        self.vel_x *= -1
                        if self.vel_x > 0: self.rect.left = ladrillo.rect.right
                        else: self.rect.right = ladrillo.rect.left
                    else:
                        self.vel_y *= -1
                        if self.vel_y > 0: self.rect.top = ladrillo.rect.bottom
                        else: self.rect.bottom = ladrillo.rect.top
                    
                    break # Salimos del bucle porque ya rebotamos

        # caída al vacío
        if self.rect.top > cfg.ALTO:
            return "PERDIDA"

        return None

    def dibujar(self, pantalla):
        # Dibujar estelas primero para que queden debajo de la pelota
        for e in self.estelas:
            e.dibujar(pantalla)

        if self.imagen:
            pantalla.blit(self.imagen, self.rect)
        else:
            pygame.draw.circle(pantalla, cfg.ROJO, self.rect.center, cfg.PELOTA_RADIO)

# ============================================================
# CLASE LADRILLO
# ============================================================
class Ladrillo:
    def __init__(self, x, y, vida, imagen_spritesheet, especial = False):
        self.rect = pygame.Rect(x, y, cfg.LADRILLO_ANCHO, cfg.LADRILLO_ALTO)
        self.vida = vida
        self.especial = especial
        self.spritesheet = imagen_spritesheet
        self.imagen = None

        # Cargar la imagen del halo una sola vez para ahorrar memoria
        try:
            self.imagen_halo = pygame.image.load(cfg.RUTA_HALO).convert_alpha()
        except Exception as e:
            print(f"Error cargando halo: {e}")
            self.imagen_halo = None

        self.actualizar_imagen()

    def actualizar_imagen(self):
        if not self.spritesheet:
            return

        mapeo_vidas = {
            1: 0, 2: 1, 3: 2, 4: 3, 5: 4, 6: 5,
            7: 6, 8: 7,
            9: 8, 10: 9,
            11: 10, 12: 11,
            13: 12, 14: 13
        }

        indice_sprite = mapeo_vidas.get(min(self.vida, 14), 0)

        COLUMNAS_SPRITESHEET = 7
        
        columna_sprite = indice_sprite % COLUMNAS_SPRITESHEET
        fila_sprite = indice_sprite // COLUMNAS_SPRITESHEET

        x_spritesheet = columna_sprite * cfg.SPRITE_LADRILLO_ANCHO
        y_spritesheet = fila_sprite * cfg.SPRITE_LADRILLO_ALTO

        try:
            recorte = self.spritesheet.subsurface((
                x_spritesheet,
                y_spritesheet,
                cfg.SPRITE_LADRILLO_ANCHO,
                cfg.SPRITE_LADRILLO_ALTO
            ))

            recorte = recorte.convert_alpha()

            self.imagen = pygame.transform.smoothscale(recorte, (self.rect.width, self.rect.height))
        except Exception as e:
            print(f"Error al recortar el sprite (vida {self.vida}): {e}")
            self.imagen = None

    def dibujar(self, pantalla):
        # Si es especial, dibujamos un halo brillante DETRÁS del ladrillo
        if self.especial and self.imagen_halo:
            # Creamos una superficie un poco más grande que el ladrillo
            halo_x = self.rect.centerx - (self.imagen_halo.get_width() // 2)
            halo_y = self.rect.centery - (self.imagen_halo.get_height() // 2)
            # Efecto de pulso usando el tiempo del juego (va de 100 a 255 de alpha)
            pulso_alpha = 150 + int(100 * math.sin(pygame.time.get_ticks() / 200.0))

            # Aplicamos la transparencia
            self.imagen_halo.set_alpha(pulso_alpha)
            
            # Lo dibujamos centrado detrás del ladrillo
            pantalla.blit(self.imagen_halo, (halo_x, halo_y))
        if self.imagen:
            pantalla.blit(self.imagen, self.rect)
        else:
            pygame.draw.rect(pantalla, cfg.COLORES_LADRILLOS[self.vida], self.rect)
            pygame.draw.rect(pantalla, cfg.NEGRO, self.rect, 1)

