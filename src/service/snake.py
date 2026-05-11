#!/usr/bin/env python3
"""
Snake movement and collision service.

Implements snake movement logic, growth, and collision detection.
"""

from enum import Enum
from src.types import Direction, Position, SnakeState, MoveResult


def move_snake(snake: SnakeState, direction: Direction, food_position: Position | None = None) -> MoveResult:
    """
    Move the snake in the given direction and handle growth/collision.
    
    Args:
        snake: Current snake state with body and direction.
        direction: Direction to move.
        food_position: Optional food position to check for eating.
    
    Returns:
        MoveResult indicating success, invalid move, or collision type.
    """
    head = snake.body[0]
    new_head = head

    if direction == Direction.UP:
        new_head = Position(head.row - 1, head.col)
    elif direction == Direction.DOWN:
        new_head = Position(head.row + 1, head.col)
    elif direction == Direction.LEFT:
        new_head = Position(head.row, head.col - 1)
    elif direction == Direction.RIGHT:
        new_head = Position(head.row, head.col + 1)
    else:
        return MoveResult.INVALID

    new_body = [new_head] + snake.body

    if new_head == food_position:
        return MoveResult.VALID

    new_body.pop()

    if new_head in snake.body:
        return MoveResult.COLLISION_SELF

    return MoveResult.VALID


def check_self_collision(snake: SnakeState) -> bool:
    """Check if snake collides with itself."""
    head = snake.body[0]
    return head in snake.body[1:]


def check_wall_collision(snake: SnakeState, width: int, height: int) -> bool:
    """Check if snake head hits a wall."""
    head = snake.body[0]
    return (
        head.row < 0
        or head.row >= height
        or head.col < 0
        or head.col >= width
    )
