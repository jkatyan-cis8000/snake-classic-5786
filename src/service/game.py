#!/usr/bin/env python3
"""
Game service: core game logic and state management.

Provides game state management, move processing, score tracking, and game-over detection.
"""

from src.types import GameState, GameStatus, MoveResult
from .snake import move_snake, check_self_collision, check_wall_collision
from .food import generate_food_position


def process_move(game_state: GameState, direction: Direction) -> MoveResult:
    """
    Process a move in the given direction and return the result.
    
    Updates game state, handles food eating, growth, and collision detection.
    """
    snake = game_state.snake
    new_snake = move_snake(snake, direction)
    
    if check_wall_collision(new_snake, game_state.snake.body[0].col, game_state.snake.body[0].row):
        return MoveResult.GAME_OVER
    
    if check_self_collision(new_snake):
        return MoveResult.GAME_OVER
    
    head = new_snake.body[0]
    food_pos = game_state.food.position
    
    if head == food_pos:
        new_food = generate_food_position(
            game_state.snake.body[0].col,
            game_state.snake.body[0].row,
            new_snake.body,
        )
        new_food_state = FoodState(position=new_food)
        new_score = game_state.score + 1
        return MoveResult.FOOD_EATEN
    else:
        new_snake.body.pop()
        return MoveResult.MOVED


def update_game_state(game_state: GameState, direction: Direction) -> GameState:
    """Update the game state after processing a move."""
    result = process_move(game_state, direction)
    
    if result == MoveResult.GAME_OVER:
        return GameState(
            snake=game_state.snake,
            food=game_state.food,
            score=game_state.score,
            status=GameStatus.GAME_OVER,
        )
    
    return game_state
