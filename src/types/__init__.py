from enum import Enum
from dataclasses import dataclass
from typing import NamedTuple


class Position(NamedTuple):
    """Grid coordinates for game elements."""
    row: int
    col: int


class Direction(Enum):
    """Cardinal directions for snake movement."""
    UP = "UP"
    DOWN = "DOWN"
    LEFT = "LEFT"
    RIGHT = "RIGHT"


class Difficulty(Enum):
    """Game difficulty levels."""
    EASY = "EASY"
    MEDIUM = "MEDIUM"
    HARD = "HARD"


@dataclass
class GameConfig:
    """Configuration for game settings and defaults."""
    board_width: int
    board_height: int
    initial_speed: int
    speed_increment: int
    base_score: int


@dataclass
class SnakeState:
    """Current state of the snake."""
    body: list[Position]
    current_direction: Direction


@dataclass
class FoodState:
    """Current state of the food."""
    position: Position


class GameStatus(Enum):
    """Possible states of the game."""
    PENDING = "pending"
    RUNNING = "running"
    GAME_OVER = "game_over"


@dataclass
class GameState:
    """Complete game state."""
    snake: SnakeState
    food: FoodState
    score: int
    status: GameStatus


class MoveResult(Enum):
    """Result of a snake movement attempt."""
    VALID = "valid"
    INVALID = "invalid"
    COLLISION_SELF = "collision_self"
    COLLISION_WALL = "collision_wall"
