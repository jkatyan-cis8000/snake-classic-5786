#!/usr/bin/env python3
"""
Snake service module: core game logic.

Provides game state management, move processing, score tracking, and game-over detection.
"""

from .snake import move_snake, check_self_collision, check_wall_collision
from .food import generate_food_position

__all__ = ["move_snake", "check_self_collision", "generate_food_position"]
