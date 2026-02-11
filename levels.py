"""
Sistema de Níveis e Mapas para o Jogo da Cobra
"""

from config import GRID_WIDTH, GRID_HEIGHT, WHITE, RED, BLUE, ORANGE


class Level:
    """Classe que representa um nível com obstáculos"""
    
    def __init__(self, level_num, name, obstacles, special_food_chance=0.1):
        self.level_num = level_num
        self.name = name
        self.obstacles = obstacles  # Lista de tuplas (x, y)
        self.special_food_chance = special_food_chance
        self.completed = False
    
    def draw(self, surface):
        """Desenha os obstáculos do nível"""
        for obstacle in self.obstacles:
            x, y = obstacle
            rect = (x * 20, y * 20, 20, 20)
            pygame.draw.rect(surface, WHITE, rect)
            pygame.draw.rect(surface, (200, 200, 200), rect, 2)  # Borda
    
    def is_obstacle(self, position):
        """Verifica se uma posição é um obstáculo"""
        return position in self.obstacles


class LevelManager:
    """Gerenciador de níveis"""
    
    def __init__(self):
        self.levels = self.create_levels()
        self.current_level_index = 0
        self.current_level = self.levels[0]
    
    def create_levels(self):
        """Cria os níveis do jogo"""
        levels = []
        
        # Nível 1: Tutorial - sem obstáculos
        level1 = Level(
            level_num=1,
            name="INICIANTE",
            obstacles=[],
            special_food_chance=0.2
        )
        levels.append(level1)
        
        # Nível 2: Obstáculos nas bordas
        level2_obstacles = []
        # Borda superior e inferior
        for x in range(GRID_WIDTH):
            if x != 0 and x != GRID_WIDTH - 1:  # Evita cantos
                level2_obstacles.append((x, 1))
                level2_obstacles.append((x, GRID_HEIGHT - 2))
        # Borda lateral
        for y in range(GRID_HEIGHT):
            if y != 0 and y != GRID_HEIGHT - 1:  # Evita cantos
                level2_obstacles.append((1, y))
                level2_obstacles.append((GRID_WIDTH - 2, y))
        
        level2 = Level(
            level_num=2,
            name="BORDAS",
            obstacles=level2_obstacles,
            special_food_chance=0.15
        )
        levels.append(level2)
        
        # Nível 3: Labirinto simples
        level3_obstacles = []
        # Corredores verticais
        for y in range(5, GRID_HEIGHT - 5):
            if y % 3 == 0:
                for x in range(5, GRID_WIDTH - 5):
                    if x % 4 == 0:
                        level3_obstacles.append((x, y))
        
        level3 = Level(
            level_num=3,
            name="LABIRINTO",
            obstacles=level3_obstacles,
            special_food_chance=0.1
        )
        levels.append(level3)
        
        # Nível 4: Obstáculos em forma de X
        level4_obstacles = []
        for i in range(GRID_WIDTH):
            # Diagonal principal
            if i < GRID_HEIGHT:
                level4_obstacles.append((i, i))
            # Diagonal secundária
            if GRID_WIDTH - 1 - i < GRID_HEIGHT:
                level4_obstacles.append((i, GRID_WIDTH - 1 - i))
        
        # Remove alguns obstáculos para criar caminhos
        level4_obstacles = [obs for obs in level4_obstacles if obs[0] % 3 != 0 or obs[1] % 3 != 0]
        
        level4 = Level(
            level_num=4,
            name="X DESAFIO",
            obstacles=level4_obstacles,
            special_food_chance=0.08
        )
        levels.append(level4)
        
        # Nível 5: Boss - muitos obstáculos
        level5_obstacles = []
        # Grade densa
        for x in range(2, GRID_WIDTH - 2, 3):
            for y in range(2, GRID_HEIGHT - 2, 3):
                level5_obstacles.append((x, y))
        
        # Remove alguns para criar caminhos estreitos
        level5_obstacles = [obs for obs in level5_obstacles if (obs[0] + obs[1]) % 4 != 0]
        
        level5 = Level(
            level_num=5,
            name="BOSS FINAL",
            obstacles=level5_obstacles,
            special_food_chance=0.05
        )
        levels.append(level5)
        
        return levels
    
    def next_level(self):
        """Passa para o próximo nível"""
        if self.current_level_index < len(self.levels) - 1:
            self.current_level_index += 1
            self.current_level = self.levels[self.current_level_index]
            return True
        return False
    
    def reset_to_first_level(self):
        """Reseta para o primeiro nível"""
        self.current_level_index = 0
        self.current_level = self.levels[0]
    
    def get_level_info(self):
        """Retorna informações do nível atual"""
        return {
            'number': self.current_level.level_num,
            'name': self.current_level.name,
            'total_levels': len(self.levels)
        }


# Import necessário para o draw
import pygame