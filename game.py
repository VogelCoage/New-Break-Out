import pygame
import sys
import random
import settings as cfg
from entities import Paleta, Pelota, Particula, Ladrillo, Corazon, ItemVida, Brillo

class Juego:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()

        self.pantalla = pygame.display.set_mode((cfg.ANCHO, cfg.ALTO))
        pygame.display.set_caption(cfg.TITULO)
        self.clock = pygame.time.Clock()

        self.total_ladrillos_inicial = 0
        self.items_cayendo = []
        self.brillos_especiales = []
        self.evento_50_disparado = False
        self.evento_75_disparado = False

        # Fuentes
        self.fuente = pygame.font.Font(None, 48)
        self.fuente_grande = pygame.font.Font(None, 100)
        self.fuente_menu = pygame.font.Font(None, 60)

        self.sonidos = self.cargar_sonidos()

        # Cargar imágenes
        self.cargar_imagenes()

        self.estado = cfg.ESTADO_MENU
        self.run = True

        # Inicializar variables de juego
        self.iniciar_nueva_partida()

    def cargar_sonidos(self):
        sonidos = {}
        try:
            sonidos['paleta'] = pygame.mixer.Sound("assets/sounds/rebote_paleta.wav")
            sonidos['pared'] = pygame.mixer.Sound("assets/sounds/rebote_laterales.wav")
            sonidos['golpe'] = pygame.mixer.Sound("assets/sounds/rebote_ladrillo.wav")
            sonidos['romper'] = pygame.mixer.Sound("assets/sounds/rompe_ladrillo.wav")
            sonidos['perder'] = pygame.mixer.Sound("assets/sounds/perder_vida.mp3")
            sonidos['game_over'] = pygame.mixer.Sound("assets/sounds/game_over.mp3")
            pygame.mixer.music.load("assets/sounds/background_theme.mp3")
            pygame.mixer.music.set_volume(0.2)
        except pygame.error as e:
            print(f"Error cargando sonidos: {e}")
        return sonidos

    def cargar_imagenes(self):
        # 1. Cargar imagen de portada
        try:
            self.imagen_portada = pygame.image.load("assets/imgs/new_break_out_portada.png").convert()
            self.imagen_portada = pygame.transform.scale(self.imagen_portada, (cfg.ANCHO, cfg.ALTO))
        except FileNotFoundError:
            self.imagen_portada = pygame.Surface((cfg.ANCHO, cfg.ALTO))
            self.imagen_portada.fill((30, 30, 30))

        # 2. Cargar imagen de fondo
        try:
            self.fondo = pygame.image.load(cfg.RUTA_FONDO).convert()
            self.fondo = pygame.transform.scale(self.fondo, (cfg.ANCHO, cfg.ALTO))
        except FileNotFoundError:
            print("Aviso: No se encontró el fondo del juego. Usando fondo negro")
            self.fondo = pygame.Surface((cfg.ANCHO, cfg.ALTO))
            self.fondo.fill(cfg.NEGRO)

        # 3. Cargar spritesheet de ladrillos
        try:
            self.spritesheet_ladrillos = pygame.image.load(cfg.RUTA_LADRILLOS).convert_alpha()
        except FileNotFoundError:
            print("Aviso: no se encontró el spritesheet de ladrillos")
            self.spritesheet_ladrillos = None

        # 4. Cargar imagen del corazón
        try:
            self.imagen_corazon = pygame.image.load(cfg.RUTA_CORAZON).convert_alpha()
        except FileExistsError:
            print("Aviso: no se encontró la imagen")
            self.imagen_corazon = None

    def iniciar_nueva_partida(self):
        self.vidas = 10
        self.juego_terminado = False
        self.victoria = False
        self.paleta = Paleta()
        self.pelota = Pelota()
        self.ladrillos = []
        self.particulas = []
        self.nivel_actual = 1

        self.items_cayendo.clear()
        self.brillos_especiales.clear()
        self.evento_50_disparado = False
        self.evento_75_disparado = False

        self.corazones = []
        self.actualizar_corazones()

        self.crear_ladrillos()

    def actualizar_corazones(self):
        self.corazones.clear()
        x_inicial = cfg.ANCHO - 50

        for i in range(self.vidas):
            x = x_inicial - (i * (cfg.CORAZON_ANCHO + cfg.CORAZON_ESPACIADO))
            y = 20
            self.corazones.append(Corazon(x, y, self.imagen_corazon))

    def crear_ladrillos(self):
        self.ladrillos.clear()

        # Seleccionar la plantilla según el nivel
        if self.nivel_actual == 1:
            plantilla = cfg.NIVEL_1
        elif self.nivel_actual == 2:
            plantilla = cfg.NIVEL_2
        elif self.nivel_actual == 3:
            plantilla = cfg.NIVEL_3
        elif self.nivel_actual == 4:
            plantilla = cfg.NIVEL_4
        else:
            plantilla = cfg.NIVEL_5

        # Calcular el espacio para centrar los ladrillos
        filas_plantilla = len(plantilla)
        columnas_plantilla = len(plantilla[0])

        espacio_total_ancho = (columnas_plantilla * cfg.LADRILLO_ANCHO) + ((columnas_plantilla - 1) * cfg.MARGEN)
        inicio_x = (cfg.ANCHO - espacio_total_ancho) // 2
        inicio_y = 60

        # Leer la matriz y dibujar los ladrillos

        for fila in range(filas_plantilla):
            for columna in range(columnas_plantilla):
                vida_inicial = plantilla[fila][columna]

                # Si la plantilla tiene un 0 no dibujamos el ladrillo
                if vida_inicial > 0:
                    x = inicio_x + columna * (cfg.LADRILLO_ANCHO + cfg.MARGEN)
                    y = inicio_y + fila * (cfg.LADRILLO_ALTO + cfg.MARGEN)

                    nuevo_ladrillo = Ladrillo(x, y, vida_inicial, self.spritesheet_ladrillos)
                    self.ladrillos.append(nuevo_ladrillo)

        self.total_ladrillos_inicial = len(self.ladrillos)

    def manejar_eventos(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.run = False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    self.run = False

                if self.estado == cfg.ESTADO_MENU:
                    if evento.key == pygame.K_SPACE:
                        self.iniciar_nueva_partida()
                        self.estado = cfg.ESTADO_JUGANDO
                        if not pygame.mixer.music.get_busy():
                            pygame.mixer.music.play(-1)

                elif self.estado == cfg.ESTADO_JUGANDO:
                    if evento.key == pygame.K_SPACE and not self.pelota.en_movimiento and not self.juego_terminado and not self.victoria:
                        self.pelota.lanzar()
                    if (self.juego_terminado or self.victoria) and evento.key == pygame.K_r:
                        self.iniciar_nueva_partida()
                        if not pygame.mixer.music.get_busy():
                            pygame.mixer.music.play(-1)

    def actualizar(self):
        if self.estado == cfg.ESTADO_JUGANDO and not self.juego_terminado and not self.victoria:
            teclas = pygame.key.get_pressed()
            self.paleta.mover(teclas)

            # Lógica de la pelota
            resultado = self.pelota.mover(self.paleta.rect, self.ladrillos, self.sonidos)

            if isinstance(resultado, tuple):
                x, y, color = resultado
                for _ in range(25):
                    self.particulas.append(Particula(x, y, color))

            # Si devolvió un objeto Ladrillo (se rompió)
            elif hasattr(resultado, 'rect'):
                ladrillo_roto = resultado

                # Generar partículas
                color = cfg.COLORES_LADRILLOS[ladrillo_roto.vida] if ladrillo_roto.vida > 0 else (255, 0, 0)

                for _ in range(25):
                    self.particulas.append(Particula(ladrillo_roto.rect.centerx, ladrillo_roto.rect.centery, color))

                # Si el ladrillo era especial, soltar la vida
                if ladrillo_roto.especial:
                    self.items_cayendo.append(ItemVida(ladrillo_roto.rect.centerx, ladrillo_roto.rect.centery, self.imagen_corazon))

                    
            elif resultado == "PERDIDA":
                self.vidas -= 1

                self.actualizar_corazones()

                if self.sonidos.get('perder'): self.sonidos['perder'].play()
                if self.vidas > 0:
                    self.pelota.reiniciar()
                else:
                    if self.sonidos.get('game_over'): self.sonidos['game_over'].play()
                    pygame.mixer.music.stop()
                    self.juego_terminado = True

            for p in self.particulas[:]:
                if not p.actualizar():
                    self.particulas.remove(p)

            # --- ACTUALIZAR BRILLOS ESPECIALES ---
            for b in self.brillos_especiales[:]:
                if not b.actualizar():
                    self.brillos_especiales.remove(b)

            # --- ACTUALIZAR CORAZONES QUE CAEN ---
            for item in self.items_cayendo[:]:
                if item.actualizar(): # Si salió de la pantalla
                    self.items_cayendo.remove(item)
                    self.vidas += 1
                    self.actualizar_corazones()

            # Generar brillos para el ladrillo especial
            for ladrillo in self.ladrillos:
                if ladrillo.especial:
                    for _ in range(random.randint(2, 4)):
                        self.brillos_especiales.append(Brillo(ladrillo.rect.centerx, ladrillo.rect.centery))

            # --- LÓGICA DE EVENTOS ESPECIALES (50% y 75%) ---
            if len(self.ladrillos) > 0:
                porcentaje_destruido = 1 - (len(self.ladrillos) / self.total_ladrillos_inicial)

                # Evento del 50% (Niveles 2, 3, 4, 5)
                if not self.nivel_actual == 1 and porcentaje_destruido >= 0.5 and not self.evento_50_disparado:
                    self.evento_50_disparado = True
                    self.activar_ladrillo_especial()

                # Evento del 75% (Solo Nivel 5)
                if self.nivel_actual == 5 and porcentaje_destruido >= 0.75 and not self.evento_75_disparado:
                    self.evento_75_disparado = True
                    self.activar_ladrillo_especial()

            # --- COMPROBAR VICTORIA / PASO DE NIVEL ---
            if len(self.ladrillos) == 0:
                if self.nivel_actual < 5:
                    self.nivel_actual += 1
                    
                    self.crear_ladrillos()

                    # Limpiamos los brillos y eventos para el nuevo nivel
                    self.items_cayendo.clear()
                    self.brillos_especiales.clear()
                    self.evento_50_disparado = False
                    self.evento_75_disparado = False

                    self.pelota.reiniciar()
                    
                    pygame.mixer.music.stop()
                    pygame.mixer.music.play(-1)
                else:
                    self.victoria = True
                    pygame.mixer.music.stop()

    def dibujar(self):
        if self.estado == cfg.ESTADO_MENU:
            self.pantalla.blit(self.imagen_portada, (0, 0))
            if pygame.time.get_ticks() % 1000 < 600:
                texto = self.fuente_menu.render("Presiona ESPACIO para jugar!", True, cfg.BLANCO)
                rect = texto.get_rect(center = (cfg.ANCHO // 2, cfg.ALTO - 150))
                self.pantalla.blit(texto, rect)

        elif self.estado == cfg.ESTADO_JUGANDO:
            self.pantalla.blit(self.fondo, (0, 0))
            # Dibujar brillos
            for b in self.brillos_especiales:
                b.dibujar(self.pantalla)

            # Dibujar ladrillos
            for ladrillo in self.ladrillos:
                ladrillo.dibujar(self.pantalla)

            # Dibujar paleta y pelota (que ya incluye sus propias estelas)
            self.paleta.dibujar(self.pantalla)
            self.pelota.dibujar(self.pantalla)

            # Texto de vidas
            #texto_vidas = self.fuente.render(f"Vidas: {self.vidas}", True, cfg.BLANCO)
            #self.pantalla.blit(texto_vidas, (20, 20))
            for corazon in self.corazones:
                corazon.dibujar(self.pantalla)

            # Dibujar partículas
            for p in self.particulas:
                p.dibujar(self.pantalla)

            # Dibujar corazones que caen
            for item in self.items_cayendo:
                item.dibujar(self.pantalla)


            # Mensajes finales
            if self.juego_terminado:
                texto = self.fuente_grande.render("GAME OVER", True, cfg.ROJO)
                rect = texto.get_rect(center = (cfg.ANCHO // 2, cfg.ALTO // 2 - 50))
                self.pantalla.blit(texto, rect)
                self.mostrar_reinicio()

            if self.victoria:
                texto = self.fuente_grande.render("HAS GANADO!!!", True, cfg.VERDE)
                rect = texto.get_rect(center = (cfg.ANCHO // 2, cfg.ALTO // 2 - 50))
                self.pantalla.blit(texto, rect)
                self.mostrar_reinicio()

        pygame.display.flip()

    def activar_ladrillo_especial(self):
        # Buscamos todos los ladrillos rojos (vida 1) que queden
        rojos = [l for l in self.ladrillos if l.vida == 1]
        if rojos:
            # Elegimos uno al azar y lo marcamos como especial
            ladrillo_elegido = random.choice(rojos)
            ladrillo_elegido.especial = True

    def mostrar_reinicio(self):
        texto = self.fuente.render("Presiona 'R' para volver a jugar o 'ESC' para salir", True, cfg.BLANCO)
        rect = texto.get_rect(center = (cfg.ANCHO // 2, cfg.ALTO // 2 + 50))
        self.pantalla.blit(texto, rect)

    def ejecutar(self):
        while self.run:
            self.manejar_eventos()
            self.actualizar()
            self.dibujar()
            self.clock.tick(cfg.FPS)

        pygame.quit()
        sys.exit()


