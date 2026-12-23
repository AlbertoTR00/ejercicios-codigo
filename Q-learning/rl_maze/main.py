import pygame
import environment as env
import numpy as np

# Parametros
margen = 5
offset = 1
fps = 60
player_size = 15
colors = {
        0: (255, 255, 255),  # Espacio vacío - blanco
        1: (100, 100, 100),  # Pared - gris
        2: (0, 255, 0),      # Punto de inicio - verde
        3: (255, 0, 0),      # Punto de meta - rojo
        4: (0, 0, 100)       # Jugador - azul
    }
rect_size = 50

#Inicialización de Pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
pygame.display.set_caption("RL Maze")
running = True

#####################################
# Funciones auxiliares
#####################################
def draw_laberinto(screen, laberinto, rect_size):
    for row_idx, row in enumerate(laberinto.map):
        for col_idx, cell in enumerate(row):
            if cell == 4:
                continue
            color = colors.get(cell, (255, 255, 255))
            pygame.draw.rect(screen, color, (col_idx * rect_size, row_idx * rect_size, rect_size, rect_size))
            pygame.draw.rect(screen, (0, 0, 0), (col_idx * rect_size, row_idx * rect_size, rect_size, rect_size), 1)  # Dibujar borde negro alrededor de cada celda

def draw_player(screen, player_row, player_col, rect_size):
    radius = rect_size // 2
    pygame.draw.circle(screen, colors[4], (player_col * rect_size + radius, player_row * rect_size + radius), radius*0.5)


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
    draw_laberinto(screen, env_instance.laberinto, rect_size)
    draw_player(screen, *player_pos , rect_size)

    #####################################################################

    pygame.display.flip()
    clock.tick(fps)

pygame.quit()