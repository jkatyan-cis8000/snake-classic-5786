from src.types import Position, FoodState, GameState, MoveResult
import random


def generate_food_position(board_width: int, board_height: int, snake_body: list[Position]) -> Position:
    """Generate a random food position that doesn't overlap with the snake."""
    while True:
        row = random.randint(0, board_height - 1)
        col = random.randint(0, board_width - 1)
        position = Position(row, col)
        if position not in snake_body:
            return position


def is_food_eaten(snake_head: Position, food_position: Position) -> bool:
    """Check if the snake has eaten the food."""
    return snake_head == food_position


def create_food_state(position: Position) -> FoodState:
    """Create a FoodState from a position."""
    return FoodState(position=position)


def update_food_if_eaten(
    game_state: GameState,
    board_width: int,
    board_height: int
) -> tuple[GameState, bool]:
    """
    Check if food was eaten and generate new food if needed.
    Returns updated game state and a boolean indicating if food was eaten.
    """
    snake_head = game_state.snake.body[0]
    if is_food_eaten(snake_head, game_state.food.position):
        new_food_position = generate_food_position(
            board_width, board_height, game_state.snake.body
        )
        new_food_state = create_food_state(new_food_position)
        new_game_state = GameState(
            snake=game_state.snake,
            food=new_food_state,
            score=game_state.score + 1,
            status=game_state.status
        )
        return new_game_state, True
    return game_state, False
