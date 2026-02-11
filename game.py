"""
Lógica principal do Jogo da Cobra
"""

import pygame
import random
import json
import sys
from collections import deque
from config import *
from levels import LevelManager


class Snake:
    """Classe que representa a cobra"""
    
    def __init__(self):
        # Começa no centro da tela
        self.reset()
    
    def reset(self):
        """Reinicia a cobra para o estado inicial"""
        self.length = 1
        self.positions = deque([(GRID_WIDTH // 2, GRID_HEIGHT // 2)])
        self.direction = RIGHT
        self.color = SNAKE_BODY_COLOR
        self.head_color = SNAKE_HEAD_COLOR
        self.score = 0
    
    def get_head_position(self):
        """Retorna a posição da cabeça da cobra"""
        return self.positions[0]
    
    def turn(self, point):
        """Muda a direção da cobra"""
        if self.length > 1 and (point[0] * -1, point[1] * -1) == self.direction:
            return  # Não pode virar para trás
        self.direction = point
    
    def move(self):
        """Move a cobra na direção atual"""
        head = self.get_head_position()
        x, y = self.direction
        new_head = (head[0] + x, head[1] + y)
        
        # Verifica colisão com as paredes
        if new_head[0] < 0 or new_head[0] >= GRID_WIDTH or new_head[1] < 0 or new_head[1] >= GRID_HEIGHT:
            return False  # Game over - colidiu com a parede
        
        # Verifica colisão consigo mesma
        if new_head in self.positions:
            return False  # Game over - colidiu consigo mesma
        
        self.positions.appendleft(new_head)
        
        # Se não cresceu, remove a cauda
        if len(self.positions) > self.length:
            self.positions.pop()
        
        return True
    
    def draw(self, surface):
        """Desenha a cobra na superfície"""
        for i, p in enumerate(self.positions):
            r = pygame.Rect((p[0] * GRID_SIZE, p[1] * GRID_SIZE), (GRID_SIZE, GRID_SIZE))
            
            # Cabeça tem cor diferente
            if i == 0:
                pygame.draw.rect(surface, self.head_color, r)
                pygame.draw.rect(surface, (93, 216, 228), r, 1)  # Borda
            else:
                pygame.draw.rect(surface, self.color, r)
                pygame.draw.rect(surface, (93, 216, 228), r, 1)  # Borda
    
    def grow(self):
        """Faz a cobra crescer"""
        self.length += 1
        self.score += 10


class Food:
    """Classe que representa a comida"""
    
    def __init__(self):
        self.position = (0, 0)
        self.color = RED
        self.randomize_position()
    
    def randomize_position(self):
        """Coloca a comida em uma posição aleatória"""
        self.position = (random.randint(0, GRID_WIDTH - 1), 
                        random.randint(0, GRID_HEIGHT - 1))
    
    def draw(self, surface):
        """Desenha a comida na superfície"""
        r = pygame.Rect((self.position[0] * GRID_SIZE, self.position[1] * GRID_SIZE), 
                       (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(surface, self.color, r)
        pygame.draw.rect(surface, (93, 216, 228), r, 1)  # Borda


class Game:
    """Classe principal do jogo"""
    
    def __init__(self, screen):
        self.screen = screen
        self.snake = Snake()
        self.food = Food()
        self.level_manager = LevelManager()
        self.state = 'MENU'  # MENU, PLAYING, GAME_OVER
        self.difficulty = 'MEDIO'
        self.high_score = self.load_high_score()
        
        # Fontes
        self.font = pygame.font.Font(None, FONT_SIZE)
        self.small_font = pygame.font.Font(None, SMALL_FONT_SIZE)
        self.menu_font = pygame.font.Font(None, MENU_FONT_SIZE)
    
    def load_high_score(self):
        """Carrega o recorde do arquivo"""
        try:
            with open(HIGH_SCORE_FILE, 'r') as f:
                data = json.load(f)
                return data.get('high_score', 0)
        except:
            return 0
    
    def save_high_score(self):
        """Salva o recorde no arquivo"""
        if self.snake.score > self.high_score:
            self.high_score = self.snake.score
            try:
                with open(HIGH_SCORE_FILE, 'w') as f:
                    json.dump({'high_score': self.high_score}, f)
            except:
                pass
    
    def handle_events(self, events):
        """Processa eventos do teclado"""
        for event in events:
            if event.type == pygame.KEYDOWN:
                if self.state == 'MENU':
                    if event.key == pygame.K_1:
                        self.difficulty = 'FACIL'
                        self.state = 'PLAYING'
                    elif event.key == pygame.K_2:
                        self.difficulty = 'MEDIO'
                        self.state = 'PLAYING'
                    elif event.key == pygame.K_3:
                        self.difficulty = 'DIFICIL'
                        self.state = 'PLAYING'
                    elif event.key == pygame.K_q:
                        return False
                
                elif self.state == 'PLAYING':
                    if event.key == pygame.K_UP:
                        self.snake.turn(UP)
                    elif event.key == pygame.K_DOWN:
                        self.snake.turn(DOWN)
                    elif event.key == pygame.K_LEFT:
                        self.snake.turn(LEFT)
                    elif event.key == pygame.K_RIGHT:
                        self.snake.turn(RIGHT)
                
                elif self.state == 'GAME_OVER':
                    if event.key == pygame.K_SPACE:
                        self.reset_game()
                    elif event.key == pygame.K_q:
                        return False
        
        return True
    
    def update(self):
        """Atualiza o estado do jogo"""
        if self.state == 'PLAYING':
            # Move a cobra
            if not self.snake.move():
                self.state = 'GAME_OVER'
                self.save_high_score()
            else:
                # Verifica colisão com obstáculos do nível
                head_position = self.snake.get_head_position()
                if self.level_manager.current_level.is_obstacle(head_position):
                    self.state = 'GAME_OVER'
                    self.save_high_score()
            
            # Verifica colisão com a comida
            if self.snake.get_head_position() == self.food.position:
                self.snake.grow()
                self.food.randomize_position()
                
                # Evita que a comida apareça dentro da cobra ou em obstáculos
                while (self.food.position in self.snake.positions or 
                       self.level_manager.current_level.is_obstacle(self.food.position)):
                    self.food.randomize_position()
                
                # Verifica se completou o nível (pontuação múltipla de 50)
                if self.snake.score > 0 and self.snake.score % 50 == 0:
                    self.complete_level()
    
    def complete_level(self):
        """Completa o nível atual e passa para o próximo"""
        if self.level_manager.next_level():
            # Reinicia a cobra no centro para o próximo nível
            self.snake.reset()
            self.food.randomize_position()
            # Evita que a comida apareça em obstáculos
            while self.level_manager.current_level.is_obstacle(self.food.position):
                self.food.randomize_position()
        else:
            # Completou todos os níveis!
            self.state = 'GAME_OVER'
    
    def draw(self):
        """Desenha o jogo na tela"""
        self.screen.fill(BLACK)
        
        if self.state == 'MENU':
            self.draw_menu()
        elif self.state == 'PLAYING':
            self.draw_playing()
        elif self.state == 'GAME_OVER':
            self.draw_game_over()
        
        pygame.display.update()
    
    def draw_menu(self):
        """Desenha a tela de menu"""
        # Título
        title = self.menu_font.render("JOGO DA COBRA", True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//4))
        self.screen.blit(title, title_rect)
        
        # Opções de dificuldade
        options = [
            ("1 - FÁCIL", 'FACIL'),
            ("2 - MÉDIO", 'MEDIO'), 
            ("3 - DIFÍCIL", 'DIFICIL')
        ]
        
        for i, (text, _) in enumerate(options):
            color = GREEN if i == 0 else WHITE
            option = self.font.render(text, True, color)
            option_rect = option.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + i * 50))
            self.screen.blit(option, option_rect)
        
        # Instruções
        instructions = self.small_font.render("Pressione 1, 2 ou 3 para iniciar", True, GRAY)
        instr_rect = instructions.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT - 100))
        self.screen.blit(instructions, instr_rect)
        
        # Recorde
        high_score_text = self.small_font.render(f"RECORDE: {self.high_score}", True, YELLOW)
        hs_rect = high_score_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT - 50))
        self.screen.blit(high_score_text, hs_rect)
    
    def draw_playing(self):
        """Desenha o jogo em andamento"""
        # Grade de fundo
        for x in range(0, SCREEN_WIDTH, GRID_SIZE):
            pygame.draw.line(self.screen, (40, 40, 40), (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
            pygame.draw.line(self.screen, (40, 40, 40), (0, y), (SCREEN_WIDTH, y))
        
        # Desenha os obstáculos do nível
        self.level_manager.current_level.draw(self.screen)
        
        # Desenha a comida
        self.food.draw(self.screen)
        
        # Desenha a cobra
        self.snake.draw(self.screen)
        
        # HUD (pontuação e nível)
        score_text = self.small_font.render(f"PONTOS: {self.snake.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        
        # Informações do nível
        level_info = self.level_manager.get_level_info()
        level_text = self.small_font.render(f"NÍVEL: {level_info['number']}/{level_info['total_levels']}", True, WHITE)
        self.screen.blit(level_text, (10, 50))
        
        level_name_text = self.small_font.render(f"{level_info['name']}", True, GREEN)
        self.screen.blit(level_name_text, (10, 90))
        
        high_score_text = self.small_font.render(f"RECORDE: {self.high_score}", True, YELLOW)
        self.screen.blit(high_score_text, (SCREEN_WIDTH - 200, 10))
    
    def draw_game_over(self):
        """Desenha a tela de game over"""
        # Fundo escuro
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))
        
        # Verifica se completou todos os níveis
        level_info = self.level_manager.get_level_info()
        if level_info['number'] == level_info['total_levels']:
            # Mensagem de vitória
            victory = self.menu_font.render("VITÓRIA!", True, GREEN)
            v_rect = victory.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//4))
            self.screen.blit(victory, v_rect)
            
            # Mensagem de parabéns
            congrats = self.font.render("Você completou todos os níveis!", True, WHITE)
            c_rect = congrats.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//3))
            self.screen.blit(congrats, c_rect)
        else:
            # Mensagem de game over normal
            game_over = self.menu_font.render("GAME OVER", True, RED)
            go_rect = game_over.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//3))
            self.screen.blit(game_over, go_rect)
        
        # Pontuação final
        score_text = self.font.render(f"PONTOS: {self.snake.score}", True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
        self.screen.blit(score_text, score_rect)
        
        # Informações do nível
        level_text = self.small_font.render(f"NÍVEL: {level_info['number']}/{level_info['total_levels']}", True, WHITE)
        self.screen.blit(level_text, (SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2 + 40))
        
        level_name_text = self.small_font.render(f"{level_info['name']}", True, GREEN)
        self.screen.blit(level_name_text, (SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2 + 80))
        
        # Recorde
        if self.snake.score >= self.high_score:
            new_record = self.font.render("NOVO RECORDE!", True, YELLOW)
            nr_rect = new_record.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 50))
            self.screen.blit(new_record, nr_rect)
        
        # Instruções
        restart = self.small_font.render("Pressione ESPAÇO para reiniciar", True, GRAY)
        r_rect = restart.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT - 100))
        self.screen.blit(restart, r_rect)
        
        quit_text = self.small_font.render("Pressione Q para sair", True, GRAY)
        q_rect = quit_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT - 50))
        self.screen.blit(quit_text, q_rect)
    
    def reset_game(self):
        """Reinicia o jogo"""
        self.snake.reset()
        self.food.randomize_position()
        self.level_manager.reset_to_first_level()
        self.state = 'PLAYING'
    
    def get_fps(self):
        """Retorna o FPS baseado na dificuldade"""
        return SNAKE_SPEED[self.difficulty]