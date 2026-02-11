"""
Configurações do Jogo da Cobra
"""

# Configurações da tela
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Configurações da grade
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Cores
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 200, 0)
BLUE = (0, 0, 255)
GRAY = (40, 40, 40)
LIGHT_GRAY = (100, 100, 100)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)

# Cores da cobra
SNAKE_HEAD_COLOR = (0, 255, 0)  # Verde brilhante para a cabeça
SNAKE_BODY_COLOR = (0, 200, 0)  # Verde mais escuro para o corpo

# Configurações da cobra
SNAKE_SPEED = {
    'FACIL': 10,
    'MEDIO': 15,
    'DIFICIL': 25
}

# Direções
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Configurações de fonte
FONT_SIZE = 36
SMALL_FONT_SIZE = 24
MENU_FONT_SIZE = 48

# Arquivo de recorde
HIGH_SCORE_FILE = "high_score.json"

# Configurações de som (se implementar)
SOUND_ENABLED = True