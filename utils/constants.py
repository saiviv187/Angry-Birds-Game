import pygame

# Screen dimensions
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 700

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
SKY_BLUE = (135, 206, 235)
BROWN = (139, 69, 19)
GREY = (128, 128, 128)

# Physics
GRAVITY = 0.5
DRAG_SENSITIVITY = 0.1
MAX_POWER = 15

# Block health
WOOD_HEALTH = 100
ICE_HEALTH = 80
STONE_HEALTH = 150

# Bird damage
RED_DAMAGE = {
    'wood': 40,
    'ice': 40,
    'stone': 40
}

CHUCK_DAMAGE = {
    'wood': 70,
    'ice': 25,
    'stone': 25
}

BLUE_DAMAGE = {
    'wood': 25,
    'ice': 70,
    'stone': 25
}

BOMB_DAMAGE = {
    'wood': 25,
    'ice': 25,
    'stone': 70
}

# Game states
STATE_MENU = 0
STATE_GAME = 1
STATE_GAMEOVER = 2

# Player positions
PLAYER1_POSITION = (250, SCREEN_HEIGHT - 200)
PLAYER2_POSITION = (SCREEN_WIDTH - 250, SCREEN_HEIGHT - 200)

# Bird generation method
BIRD_GENERATION = "RANDOM"  # "RANDOM" or "BATCH"