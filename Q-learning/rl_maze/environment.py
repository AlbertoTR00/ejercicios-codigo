import numpy as np
import laberinto as lb

init_point = (0, 0)
goal_point = (9, 9)

# Parámetros del entorno
ARRIBA = 0
ABAJO = 1
IZQUIERDA = 2
DERECHA = 3
STEPS_LIMIT = 200

##############
# Funciones
##############

class environment():
    def __init__(self):
        self.laberinto = lb.laberinto(10, 10)
        self.init_point = init_point
        self.goal_point = goal_point
        self.laberinto.set_init_point(*init_point)
        self.laberinto.set_goal_point(*goal_point)
        self.player_pos = init_point
        self.steps = 0

    def reset(self):
        self.player_pos = self.init_point
        self.steps = 0
        return self.player_pos

    def get_player_pos(self):
        return self.player_pos

    def get_steps(self):
        return self.steps

    def step(self, action):
        self.steps += 1
        row, col = self.player_pos
        if action == ARRIBA:
            new_row, new_col = row - 1, col
        elif action == ABAJO:
            new_row, new_col = row + 1, col
        elif action == IZQUIERDA:
            new_row, new_col = row, col - 1
        elif action == DERECHA:
            new_row, new_col = row, col + 1
        else:
            raise ValueError("Acción no válida")

        if self.laberinto.is_valid_move(new_row, new_col):
            self.player_pos = (new_row, new_col)
            reward = -0.01
        else:
            reward = -0.1

        done = self.player_pos == self.goal_point
        if done:
            reward = 1
        elif self.steps >= STEPS_LIMIT:
            done = True
            reward = -1
        return self.player_pos, reward, done
