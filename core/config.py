"""Constantes globales de OneRpgpice."""

SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 768
FPS = 60
TITLE = "OneRpgpice"

# Progresion
MAX_LEVEL = 99
XP_BASE = 100
XP_EXPONENT = 1.6

GROWTH_PER_LEVEL = {
    "max_hp": 12,
    "attack": 3,
    "defense": 2,
    "speed": 1,
    "max_haki": 2,
}

# Combate en tiempo real
ATTACK_COOLDOWN = 0.6        # segundos entre ataques basicos
DODGE_DURATION = 0.25        # segundos de invulnerabilidad al esquivar
DODGE_COOLDOWN = 1.0         # segundos entre esquives
DEFENSE_FACTOR = 0.5         # cuanta defensa resta del ataque
MIN_DAMAGE = 1