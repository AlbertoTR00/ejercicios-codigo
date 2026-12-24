import numpy as np

class QLearningAgent:
    def __init__(self, epsilon=0.1, alpha=0.1, gamma=0.95):
        self.Q = np.zeros((10, 10, 4))  # Assuming 100 states and 4 actions
        self.epsilon = epsilon
        self.alpha = alpha
        self.gamma = gamma

    def get_state(self, player_pos):
        return self.Q[player_pos[0], player_pos[1], :]

    def learn(self, player_pos, action, reward, next_player_pos, done):
        max_next_q = np.max(self.get_state(next_player_pos))
        if done:
            max_next_q = 0
        self.Q[player_pos[0], player_pos[1], action] += self.alpha * (reward + self.gamma * max_next_q - self.Q[player_pos[0], player_pos[1], action])

    def run(self, player_pos):
        if np.random.rand() < self.epsilon:
            return np.random.choice([0, 1, 2, 3])
        return int(np.argmax(self.get_state(player_pos)))

    def update_epsilon(self, epsilon):
        self.epsilon = epsilon

    def get_epsilon(self):
        return self.epsilon
