import pygame
import environment as env
import numpy as np
import gui

#Inicialización de Pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
pygame.display.set_caption("RL Maze")
running = True

#####################################
# Funciones auxiliares
#####################################



#Inicialización del juego
env_instance = env.environment()
player_pos = env.init_point
reward_acc = 0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            reward = 0
            done = False
            if event.key == pygame.K_DOWN:
                player_pos, reward, done = env_instance.step(env.ABAJO)
            elif event.key == pygame.K_UP:
                player_pos, reward, done = env_instance.step(env.ARRIBA)
            elif event.key == pygame.K_LEFT:
                player_pos, reward, done = env_instance.step(env.IZQUIERDA)
            elif event.key == pygame.K_RIGHT:
                player_pos, reward, done = env_instance.step(env.DERECHA)
            reward_acc += reward
            if done:
                print(f"Goal reached+! Total reward: {reward_acc}, Steps: {env_instance.get_steps()}")
                player_pos = env_instance.reset()
                reward_acc = 0

    screen.fill((0, 0, 0))

    # El juego va aqui
    #####################################################################
    
    gui.draw_dashboard(screen, env_instance.laberinto, player_pos, env_instance.get_steps(), reward_acc, clock.get_fps())

    #####################################################################

    pygame.display.flip()
    clock.tick(gui.fps)

pygame.quit()
