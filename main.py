#!/usr/bin/env python3
"""
Jogo da Cobra em Python usando Pygame
Desenvolvido por Cline AI
"""

import pygame
import sys
from game import Game
from config import SCREEN_WIDTH, SCREEN_HEIGHT, FPS


def main():
    """Função principal que inicializa o jogo"""
    pygame.init()
    
    # Configurar a janela do jogo
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Jogo da Cobra - Cline AI")
    clock = pygame.time.Clock()
    
    # Inicializar o jogo
    game = Game(screen)
    
    # Loop principal do jogo
    running = True
    while running:
        # Controlar a taxa de quadros baseado na dificuldade
        clock.tick(game.get_fps())
        
        # Processar eventos
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        
        # Delegar eventos para o jogo
        if not game.handle_events(events):
            running = False
        
        # Atualizar o estado do jogo
        game.update()
        
        # Desenhar tudo na tela
        game.draw()
        
        # Atualizar a tela
        pygame.display.flip()
    
    # Encerrar o Pygame
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()