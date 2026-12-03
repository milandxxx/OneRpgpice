# Constantes globales del juego OneRpgpice
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Ventana
WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60
WINDOW_TITLE = "OneRpgpice"

# Mundo
TILE_SIZE = 32

# Rutas
DATA_DIR = os.path.join(BASE_DIR, "data")
SAVES_DIR = os.path.join(BASE_DIR, "saves")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

# Colores tematicos (RGB)
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_SEA = (30, 90, 170)
COLOR_SAND = (224, 200, 120)
COLOR_GRASS = (60, 140, 60)
COLOR_WALL = (110, 80, 50)
COLOR_PLAYER = (220, 40, 40)
COLOR_ENEMY = (120, 30, 140)
COLOR_HP_FULL = (50, 200, 70)
COLOR_HP_EMPTY = (180, 40, 40)
COLOR_PANEL = (20, 20, 40)
COLOR_TEXT = (240, 240, 240)

# Combate
DAMAGE_RANDOM_MIN = 0.9
DAMAGE_RANDOM_MAX = 1.1
FLEE_CHANCE = 0.5
