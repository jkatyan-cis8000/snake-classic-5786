#!/usr/bin/env python3
"""
CLI UI: display, input handling, and game rendering.

Provides terminal-based display and keyboard input for the Snake game.
"""

import sys
import termios
import tty
import select

from src.types import GameState, Direction


def clear_screen() -> None:
    """Clear the terminal screen."""
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()


def render_game(game_state: GameState, width: int, height: int) -> None:
    """Render the current game state to the terminal."""
    grid = [["." for _ in range(width)] for _ in range(height)]
    
    for pos in game_state.snake.body:
        if 0 <= pos.row < height and 0 <= pos.col < width:
            grid[pos.row][pos.col] = "O"
    
    food = game_state.food.position
    if 0 <= food.row < height and 0 <= food.col < width:
        grid[food.row][food.col] = "X"
    
    sys.stdout.write("\n".join("".join(row) for row in grid))
    sys.stdout.write(f"\n\nScore: {game_state.score}\n")
    sys.stdout.flush()


def get_key(timeout: float = 0.1) -> str | None:
    """Get a keypress with optional timeout."""
    if select.select([sys.stdin], [], [], timeout)[0]:
        return sys.stdin.read(1)
    return None


def handle_input(game_state: GameState) -> Direction:
    """Handle keyboard input and return new direction."""
    key = get_key(timeout=0.05)
    if key is None:
        return game_state.snake.current_direction
    
    if key == "\x1b":
        return game_state.snake.current_direction
    
    direction_map = {
        "w": Direction.UP,
        "s": Direction.DOWN,
        "a": Direction.LEFT,
        "d": Direction.RIGHT,
    }
    
    return direction_map.get(key, game_state.snake.current_direction)
