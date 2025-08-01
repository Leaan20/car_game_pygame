# Importaciones
import pygame, sys
from pygame.locals import *
import random, time

# Antes de continuar con el resto del codigo, es necesario el metodo init
pygame.init()



# Colores que vamos a utilizar, utiliza el formato RGB, usamos mayusculas para indicar que son constantes
BLACK = (0,0,0)           # black
WHITE = (255, 255, 255)   # White
GREY =  (128, 128, 128)   # Grey
BLUE  = (0, 0, 255)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)

# FPS o fotogramas por segundo, se utiliza para programar la actualizacion de la imagen reproducida

fps_value = 40
FramePerSec = pygame.time.Clock()

"""la coordenada(0,0) es el margen superior izquierdo, mientras que el (valor final, valor final) implicaria el margen inferior derecho  en este caso (300,300) , los puntos x e y se iran modificando en la medida que se mueve por la pantalla , los valores de x aumentan o disminuyen de izquierda a derecha , y el punto y se modifica hacia arriba o abajo"""
WIDTH = 400
HEIGHT = 600
SPEED = 5
SCORE = 0

# Fuentes
font = pygame.font.SysFont("Verdana", 60)
font_small = pygame.font.SysFont("Verdana", 20)
game_over = font.render("Game Over", True, BLACK)
# Imagen de fondo
background = pygame.image.load("background/AnimatedStreet.png")
pygame.mixer.music.load('music/background.wav')
# iniciamos la musica de fondo
pygame.mixer.music.play(-1)

# display nos permite generar la pantalla con su metodo set_mode(anchura,altura) en forma de tupla, ya que son valores fijos
DISPLAYSURF = pygame.display.set_mode((WIDTH,HEIGHT))
# El metodo fill determina el color de fondo
DISPLAYSURF.fill(WHITE)
# El metodo set_caption, determina el titulo del juego
pygame.display.set_caption("Car Game")



    # creamos las clases para nuestros personajes
    # ENEMIGO
class Enemy(pygame.sprite.Sprite):
    # constructor
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("sprites/Enemy.png")
        self.image = pygame.transform.scale(self.image, (80, 100))
        self.rect = self.image.get_rect()
        # punto de inicio alaeatorio
        self.rect.center = (random.randint(40, WIDTH - 40),0)

    def move(self):
        # llamamos a SCORE como variable global
        global SCORE
        self.rect.move_ip(0,SPEED)
        if (self.rect.bottom > 600):
            SCORE += 1
            self.rect.top = 0
            self.rect.center = (random.randint(40, WIDTH - 40), 0)

    # def draw(self, surface):
    #     surface.blit(self.image, self.rect)
    
    # JUGADOR
    # con pygame.sprite.Sprite determinamos que es una clase hija de Sprite
class Player(pygame.sprite.Sprite):
    def __init__(self):
        # Aca llamamos al constructor de la clase Sprite
        super().__init__()
        # image.load determina la direccion de nuestra imagen para el objeto
        self.image = pygame.image.load("sprites/Player.png")
        self.image = pygame.transform.scale(self.image, (80, 100))
        # aqui determinaremos los margenes del objeto
        self.rect = self.image.get_rect()
        # La posicion inicial del objeto
        self.rect.center = (160, 520)
    # Con el metodo update, definimos los movimientos del jugador segun las teclas presionadas

    def update(self):
        pressed_keys = pygame.key.get_pressed()
       #if pressed_keys[K_UP]:
            #self.rect.move_ip(0, -5)
       #if pressed_keys[K_DOWN]:
            #self.rect.move_ip(0,5)
         # move_ip()Toma dos parámetros: el primero representa la distancia a recorrer en la dirección X y el segundo, la distancia a recorrer en la dirección Y.
         # Las dos declaraciones if if self.rect.left > 0:garantizan if self.rect.left > 0:que el jugador no pueda moverse fuera de la pantalla.
        if self.rect.left > 0:
              if pressed_keys[K_LEFT]:
                  self.rect.move_ip(-5, 0)
        if self.rect.right < WIDTH:
              if pressed_keys[K_RIGHT]:
                  self.rect.move_ip(5, 0)
    # el metodo blit() tiene como parametros , la superficie sobre la que se dibujara, la segunda el objeto a dibujar, en este caso es una imagen que lo trata como superficie
    # def draw(self, surface):
    #     surface.blit(self.image, self.rect)
    def move(self):
        self.update()

# Instanciamos los objetos de las clases Player y Enemy
P1 = Player()
E1 = Enemy()

# Aqui creamos un grupo de enemigos, con sprite.Group()
# Generar los grupos lo hace mas facil de manejar que hacerlo con las entidades por separado
# 1 grupo de enemigos y 1 grupo que contiene a todos los sprites
# con el metodo add , podemos agregar un sprite a un grupo
enemies = pygame.sprite.Group()
enemies.add(E1)
all_sprites = pygame.sprite.Group()
all_sprites.add(P1)
all_sprites.add(E1)


# nuevo evento personalizado, como eventos de usuario
INC_SPEED = pygame.USEREVENT + 1
# funcion del modulo time de pygame, set_timer() que permite llamar al evento creado cada tanto tiempo que podemos manejar
pygame.time.set_timer(INC_SPEED, 1000)

# Los eventos son las acciones que se producen durante el transcurso del juego, como asi tambien pygame.event.get() nos devuelve una lista de objetos de tipos de eventos



control = True

# Bucle donde inicia y ocurre el juego.
while control:
    # recorremos los eventos que pueden ocurrir
    for event in pygame.event.get():
        # evento para aumentar la velocidad , siempre que sea llamado, aumenta la velocidad del sprite enemigo
        if event.type == INC_SPEED:
              SPEED += 0.5

        # si hay un evento de cierre , damos fin al programa
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    # refresca o recarga de la pantalla , ponemos la imagen de fondo
    DISPLAYSURF.blit(background, (0,0))
    
    scores = font_small.render(str(SCORE), True, BLACK)
    DISPLAYSURF.blit(scores, (10,10))
    # da movilidad y redibuja todos los sprites (o personajes)
    for entity in all_sprites:
        DISPLAYSURF.blit(entity.image, entity.rect)
        # al trabajarlo como grupo , podemos llamar a un metodo para todos los sprites del grupo
        entity.move()
    # al producirse alguna colision, finaliza el juego
    # La spritecollideany(), 2 parametros, el primero debe ser un sprite normal, el segundo debe ser un grupo de sprites, compara los sprites para ver si tienen contacto el uno con el otro
    if pygame.sprite.spritecollideany(P1, enemies):
          pygame.mixer.music.stop()
          pygame.mixer.Sound('music/crash.wav').play()
          time.sleep(0.5)
          # al momento de la colision
          DISPLAYSURF.fill(RED)
          DISPLAYSURF.blit(game_over, (30,250))

          pygame.display.update()
          # si se produce una colision, matamos todos los sprites, y mostramos una pantalla en rojo
          for entity in all_sprites:
                entity.kill()
          time.sleep(2)
          pygame.quit()
          sys.exit()


    # este metodo permite mantener actualizado ante cada accion que se produzca
    pygame.display.update()
    FramePerSec.tick(fps_value)


    