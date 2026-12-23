import numpy as np

class laberinto():
    def __init__(self, rows, cols):
        # self.map = np.zeros((rows, cols))
        self.map = np.array([[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                             [1, 1, 1, 0, 1, 1, 1, 1, 1, 0],
                             [1, 0, 0, 0, 1, 0, 1, 0, 0, 0],
                             [1, 0, 1, 1, 1, 0, 1, 1, 1, 0],
                             [1, 0, 1, 0, 0, 0, 0, 0, 0, 1],
                             [1, 0, 1, 0, 1, 1, 1, 1, 0, 0],
                             [1, 0, 0, 0, 1, 0, 0, 1, 0, 0],
                             [1, 0, 1, 0, 1, 0, 0, 1, 0, 1],
                             [1, 1, 1, 1, 1, 0, 0, 1, 0, 0],
                             ])

    def set_init_point(self, start_row, start_col):
        self.map[start_row, start_col] = 2 
        return self.map

    def set_goal_point(self, goal_row, goal_col):
        self.map[goal_row, goal_col] = 3  
        return self.map

    def set_wall(self, wall_row, wall_col):
        self.map[wall_row, wall_col] = 1  
        return self.map

    def set_player(self, player_row, player_col):
        self.map[player_row, player_col] = 4
        return self.map

    def set_empty(self, row, col):
        self.map[row, col] = 0
        return self.map

    def is_valid_move(self, row, col):
        if row < 0 or row >= self.map.shape[0] or col < 0 or col >= self.map.shape[1]:
            return False
        if self.map[row, col] == 1:
            return False
        return True
    