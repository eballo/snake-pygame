from types import SimpleNamespace

import pytest

from snake.models.snake import Snake
from snake.settings import BLUE, GREEN, WHITE, YELLOW

COLORS = [GREEN, BLUE, WHITE, YELLOW]


def make_game_manager(color_index: int = 0) -> SimpleNamespace:
    return SimpleNamespace(snake_colors=COLORS, snake_color_index=color_index)


@pytest.mark.parametrize("number, color", [(1, GREEN), (2, BLUE), (4, YELLOW), (5, GREEN)])
def test_remote_player_color_matches_its_number(number, color):
    data = {"player": number, "positions": [[0, 0]], "direction": [1, 0], "length": 3, "lives": 1}

    snake = Snake.update_from_json(make_game_manager(), data)

    assert snake.color == color


def test_soft_reset_uses_the_newly_selected_color():
    game_manager = make_game_manager()
    game_manager.snake_sprites = SimpleNamespace(add=lambda segment: None)
    snake = Snake(game_manager)
    game_manager.snake_color_index = 1

    snake.soft_reset()

    assert tuple(snake.positions[0].image.get_at((0, 0)))[:3] == BLUE
