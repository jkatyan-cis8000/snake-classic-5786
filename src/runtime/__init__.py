#!/usr/bin/env python3
"""
Snake game runtime: app lifecycle, orchestration, and main entry point.

Wires together all components (config, types, service, ui) and runs the game loop.
"""

import argparse
import sys
import time

from src.types import (
    Difficulty,
    Direction,
    GameState,
    GameStatus,
    Position,
    SnakeState,
    FoodState,
    GameConfig,
    MoveResult,
)
from src.config import DEFAULT_CONFIG, DIFFICULTY_SETTINGS
from src.service.snake import move_snake, check_self_collision, check_wall_collision
from src.service import food
from src.ui import render_game, handle_input, clear_screen


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for difficulty selection."""
    parser = argparse.ArgumentParser(
        description="Snake game - navigate a growing snake to eat food while avoiding collisions"
    )
    parser.add_argument(
        "--difficulty",
        type=str,
        choices=["easy", "medium", "hard"],
        default="medium",
        help="Game difficulty level (default: medium)",
    )
    return parser.parse_args()


def initialize_game(config: GameConfig) -> GameState:
    """Initialize a new game state with default values."""
    center_row = config.board_height // 2
    center_col = config.board_width // 2

    initial_snake = [
        Position(center_row, center_col),
        Position(center_row, center_col - 1),
        Position(center_row, center_col - 2),
    ]

    snake_state = SnakeState(
        body=initial_snake,
        current_direction=Direction.RIGHT,
    )

    from src.service.food import generate_food_position
    food_position = generate_food_position(
        config.board_width,
        config.board_height,
        initial_snake,
    )
    food_state = FoodState(position=food_position)

    return GameState(
        snake=snake_state,
        food=food_state,
        score=0,
        status=GameStatus.RUNNING,
    )


def create_game_state(config: GameConfig) -> GameState:
    """Initialize the game state with default values."""
    center_row = config.board_height // 2
    center_col = config.board_width // 2

    initial_snake = [
        Position(center_row, center_col),
        Position(center_row, center_col - 1),
        Position(center_row, center_col - 2),
    ]

    snake_state = SnakeState(
        body=initial_snake,
        current_direction=Direction.RIGHT,
    )

    food_position = generate_food_position(
        config.board_width,
        config.board_height,
        initial_snake,
    )
    food_state = FoodState(position=food_position)

    return GameState(
        snake=snake_state,
        food=food_state,
        score=0,
        status=GameStatus.RUNNING,
    )


class GameLoop:
    """Main game loop orchestrator."""

    def __init__(self, config: GameConfig, difficulty: Difficulty):
        self.config = config
        self.difficulty = difficulty
        self.game_state = create_game_state(config)
        self.speed = DIFFICULTY_SETTINGS[difficulty]["speed"]
        self.running = True

    def handle_input(self) -> None:
        """Handle user input from UI layer."""
        new_direction = handle_input(self.game_state)
        self.game_state.snake.current_direction = new_direction

    def update_game_state(self) -> None:
        """Update game state based on current actions."""
        snake = self.game_state.snake
        food_state = self.game_state.food

        new_snake = move_snake(snake, snake.current_direction)
        
        head = new_snake.body[0]
        
        if check_wall_collision(new_snake, self.config.board_width, self.config.board_height):
            self.game_state.status = GameStatus.GAME_OVER
            return
        
        if check_self_collision(new_snake):
            self.game_state.status = GameStatus.GAME_OVER
            return

        if head == food_state.position:
            new_food_pos = generate_food_position(
                self.config.board_width,
                self.config.board_height,
                new_snake.body,
            )
            self.game_state.food = FoodState(position=new_food_pos)
            self.game_state.score += 1
            self.game_state.snake = new_snake
        else:
            new_snake.body.pop()
            self.game_state.snake = new_snake

    def _check_collision(self, position: Position) -> bool:
        """Check if position collides with walls or self."""
        if position.row < 0 or position.row >= self.config.board_height:
            return True
        if position.col < 0 or position.col >= self.config.board_width:
            return True
        if position in self.game_state.snake.body[1:]:
            return True
        return False

    def render(self) -> None:
        """Render the game state using UI layer."""
        clear_screen()
        render_game(self.game_state, self.config.board_width, self.config.board_height)

    def run(self) -> None:
        """Execute the main game loop."""
        while self.running and self.game_state.status == GameStatus.RUNNING:
            self.handle_input()
            self.update_game_state()
            self.render()
            time.sleep(self.speed / 1000.0)


def main() -> int:
    """Main entry point for the Snake game."""
    args = parse_args()

    difficulty_map = {
        "easy": Difficulty.EASY,
        "medium": Difficulty.MEDIUM,
        "hard": Difficulty.HARD,
    }
    difficulty = difficulty_map[args.difficulty]

    config = DEFAULT_CONFIG

    game_loop = GameLoop(config, difficulty)
    game_loop.run()

    return 0


if __name__ == "__main__":
    sys.exit(main())
