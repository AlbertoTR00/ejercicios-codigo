import pygame
from functools import lru_cache

fps = 60
g_rect_size = 44
g_board_origin = (24, 88)
g_palette = {
    "fondo": (17, 22, 31),
    "camino": (31, 43, 58),
    "pared": (79, 94, 112),
    "inicio": (22, 76, 59),
    "meta": (22, 163, 74),
    "jugador": (96, 165, 250),
    "panel": (24, 34, 48),
    "borde": (51, 65, 85),
    "tarjeta": (36, 49, 66),
    "texto": (237, 242, 249),
    "secundario": (148, 163, 184),
    "boton": (37, 99, 235),
    "exito": (74, 222, 128),
    "error": (248, 113, 113)
}
g_colors = {
    0: g_palette["camino"],
    1: g_palette["pared"],
    2: g_palette["inicio"],
    3: g_palette["meta"]
}

@lru_cache(maxsize=None)
def _font(size, bold=False):
    return pygame.font.SysFont("Segoe UI", size, bold=bold)

def _draw_text(screen, text, size, color, x, y, bold=False, align="topleft"):
    surface = _font(size, bold).render(text, True, color)
    rect = surface.get_rect()
    setattr(rect, align, (x, y))
    screen.blit(surface, rect)

def _draw_header(screen):
    _draw_text(screen, "RL MAZE", 24, g_palette["texto"], 24, 20, True)
    _draw_text(screen, "REINFORCEMENT LEARNING LAB", 12, g_palette["secundario"], 24, 53)
    pygame.draw.rect(screen, (31, 60, 53), (644, 25, 132, 32), border_radius=7)
    pygame.draw.circle(screen, g_palette["exito"], (659, 41), 4)
    _draw_text(screen, "Modo manual", 14, g_palette["exito"], 714, 41, True, "center")

def _draw_laberinto(screen, laberinto):
    origin_x, origin_y = g_board_origin
    for row_idx, row in enumerate(laberinto.map):
        for col_idx, cell in enumerate(row):
            x = origin_x + col_idx * g_rect_size
            y = origin_y + row_idx * g_rect_size
            color = g_colors.get(cell, g_palette["camino"])
            pygame.draw.rect(screen, color, (x, y, g_rect_size - 3, g_rect_size - 3), border_radius=5)

def _draw_player(screen, player_pos):
    row, col = player_pos
    origin_x, origin_y = g_board_origin
    center_offset = (g_rect_size - 3) // 2
    center = (origin_x + col * g_rect_size + center_offset, origin_y + row * g_rect_size + center_offset)
    pygame.draw.circle(screen, g_palette["jugador"], center, 14)

def _draw_card(screen, label, value, x, y, color):
    pygame.draw.rect(screen, g_palette["tarjeta"], (x, y, 128, 69), border_radius=7)
    _draw_text(screen, label, 10, g_palette["secundario"], x + 11, y + 9)
    _draw_text(screen, value, 25, color, x + 11, y + 27, True)

def _draw_button(screen, label, rect, background, color):
    pygame.draw.rect(screen, background, rect, border_radius=6)
    _draw_text(screen, label, 14, color, *pygame.Rect(rect).center, align="center")

def _draw_panel(screen, player_pos, steps, reward, episode):
    panel = pygame.Rect(480, 88, 296, 440)
    pygame.draw.rect(screen, g_palette["panel"], panel, border_radius=10)
    pygame.draw.rect(screen, g_palette["borde"], panel, width=1, border_radius=10)
    _draw_text(screen, "MÉTRICAS DE SESIÓN", 15, g_palette["texto"], 494, 103, True)

    reward_color = g_palette["texto"]
    if reward < 0:
        reward_color = g_palette["error"]
    elif reward > 0:
        reward_color = g_palette["exito"]
    _draw_card(screen, "EPISODIO", str(episode), 494, 132, g_palette["texto"])
    _draw_card(screen, "MOVIMIENTOS", str(steps), 630, 132, g_palette["texto"])
    _draw_card(screen, "RECOMPENSA", f"{reward:.2f}", 494, 209, reward_color)
    _draw_card(screen, "MEJOR RESULTADO", "--", 630, 209, g_palette["texto"])

    row, col = player_pos
    _draw_text(screen, "POSICIÓN DEL AGENTE", 12, g_palette["secundario"], 494, 299)
    _draw_text(screen, f"X: {col}  Y: {row}", 13, g_palette["texto"], 758, 299, align="topright")
    pygame.draw.line(screen, g_palette["borde"], (494, 325), (758, 325))
    _draw_text(screen, "MODO DE JUEGO", 12, g_palette["secundario"], 494, 336)
    pygame.draw.rect(screen, g_palette["fondo"], (494, 358, 264, 36), border_radius=6)
    _draw_button(screen, "Manual", (498, 362, 128, 28), g_palette["boton"], g_palette["texto"])
    _draw_button(screen, "Agente IA", (626, 362, 128, 28), g_palette["fondo"], g_palette["secundario"])
    _draw_button(screen, "Reiniciar episodio", (494, 409, 264, 38), g_palette["borde"], g_palette["texto"])
    _draw_button(screen, "Entrenar agente", (494, 457, 264, 38), g_palette["boton"], g_palette["texto"])
    _draw_text(screen, "Q-Learning · Pendiente", 11, g_palette["secundario"], 626, 510, align="center")

def draw_dashboard(screen, laberinto, player_pos, steps, reward, current_fps, episode):
    screen.fill(g_palette["fondo"])
    _draw_header(screen)
    _draw_laberinto(screen, laberinto)
    _draw_player(screen, player_pos)
    _draw_panel(screen, player_pos, steps, reward, episode)
    _draw_text(screen, "RL MAZE v0.1", 11, g_palette["secundario"], 24, 553)
    _draw_text(screen, f"{current_fps:.0f} FPS", 11, g_palette["secundario"], 776, 553, align="topright")
