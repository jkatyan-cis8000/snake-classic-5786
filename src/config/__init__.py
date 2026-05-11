from src.types import Difficulty, GameConfig

DEFAULT_BOARD_WIDTH = 20
DEFAULT_BOARD_HEIGHT = 20

DIFFICULTY_SETTINGS = {
    Difficulty.EASY: {"speed": 150, "score_multiplier": 1.0},
    Difficulty.MEDIUM: {"speed": 100, "score_multiplier": 1.5},
    Difficulty.HARD: {"speed": 50, "score_multiplier": 2.0},
}

COLORS = {
    "snake_head": "#00FF00",
    "snake_body": "#00CC00",
    "food": "#FF0000",
    "background": "#000000",
    "wall": "#FFFFFF",
}

DEFAULT_CONFIG = GameConfig(
    board_width=DEFAULT_BOARD_WIDTH,
    board_height=DEFAULT_BOARD_HEIGHT,
    initial_speed=100,
    speed_increment=5,
    base_score=10,
)
