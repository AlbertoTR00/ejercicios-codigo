import pygame
import environment as env
import numpy as np
import gui
from agents.random_agent import RandomAgent
from agents.qlearning_agent import QLearningAgent

#Inicialización de Pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
pygame.display.set_caption("RL Maze")
running = True
modo = "qlearning_agent"

#####################################
# Funciones auxiliares
#####################################

def update_epoch():
    global episode, agent
    episode += 1
    if modo == "qlearning_agent":
        agent.update_epsilon(max(0.01, agent.get_epsilon() * 0.995))


#Inicialización del juego
env_instance = env.environment()
if modo == "random_agent":
    agent = RandomAgent()
elif modo == "qlearning_agent":
    agent = QLearningAgent(epsilon=0.1, alpha=0.1, gamma=0.95)
player_pos = env.init_point
player_pos_anterior = player_pos
reward_acc = 0
episode = 1

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if modo == "manual":
            if event.type == pygame.KEYDOWN:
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
                if env_instance.get_steps() >= env.STEPS_LIMIT:
                    print(f"Max steps reached! Total reward: {reward_acc}, Steps: {env_instance.get_steps()}")
                    player_pos = env_instance.reset()
                    reward_acc = 0
                    update_epoch()
                elif done:
                    print(f"Goal reached! Total reward: {reward_acc}, Steps: {env_instance.get_steps()}")
                    player_pos = env_instance.reset()
                    reward_acc = 0
                    update_epoch()

    if modo == "random_agent":
        reward = 0
        done = False
        action = agent.run(player_pos)
        player_pos, reward, done = env_instance.step(action)
        reward_acc += reward
        if env_instance.get_steps() >= env.STEPS_LIMIT:
            print(f"Max steps reached! Total reward: {reward_acc}, Steps: {env_instance.get_steps()}")
            player_pos = env_instance.reset()
            reward_acc = 0
            update_epoch()
        elif done:
            print(f"Goal reached! Total reward: {reward_acc}, Steps: {env_instance.get_steps()}")
            player_pos = env_instance.reset()
            reward_acc = 0
            update_epoch()

    if modo == "qlearning_agent":
        reward = 0
        done = False
        action = agent.run(player_pos)
        player_pos, reward, done = env_instance.step(action)
        player_pos_anterior = player_pos
        reward_acc += reward
        agent.learn(player_pos_anterior, action, reward, player_pos, done)
        if env_instance.get_steps() >= env.STEPS_LIMIT:
            print(f"Max steps reached! Total reward: {reward_acc}, Steps: {env_instance.get_steps()}")
            player_pos = env_instance.reset()
            reward_acc = 0
            update_epoch()
        elif done:
            print(f"Goal reached! Total reward: {reward_acc}, Steps: {env_instance.get_steps()}")
            player_pos = env_instance.reset()
            reward_acc = 0
            update_epoch()
        

    # El juego va aqui
    #####################################################################
    
    gui.draw_dashboard(screen, env_instance.laberinto, player_pos, env_instance.get_steps(), reward_acc, clock.get_fps(), episode)

    #####################################################################

    pygame.display.flip()
    clock.tick(gui.fps)

pygame.quit()
