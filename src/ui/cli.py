import sys
import termios
import tty
import select
from typing import Callable

from src.types import GameState, Direction, GameStatus
from src.config import DEFAULT_CONFIG, DIFFICULTY_SETTINGS


class CLIUI:
    """CLI user interface for Snake game."""

    def __init__(self):
        self.original_settings = None

    def setup_terminal(self):
        """Configure terminal for raw input mode."""
        self.original_settings = termios.tcgetattr(sys.stdin)

    def teardown_terminal(self):
        """Restore terminal settings."""
        if self.original_settings:
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, self.original_settings)

    def _get_key(self, timeout: float = 0.0) -> str | None:
        """Read a single keypress from stdin."""
        if timeout > 0:
            ready, _, _ = select.select([sys.stdin], [], [], timeout)
            if not ready:
                return None

        try:
            fd = sys.stdin.fileno()
            old_settings = termios.tcgetattr(fd)
            try:
                tty.setraw(fd)
                ch = sys.stdin.read(1)
                if ch == "\x1b":
                    ch += sys.stdin.read(2)
                    return ch
                return ch
            finally:
                termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        except Exception:
            return None

    def _parse_key(self, key: str) -> Direction | None:
        """Parse key input into a Direction."""
        if key in ("\x1b[A", "w", "W"):
            return Direction.UP
        elif key in ("\x1b[B", "s", "S"):
            return Direction.DOWN
        elif key in ("\x1b[D", "a", "A"):
            return Direction.LEFT
        elif key in ("\x1b[C", "d", "D"):
            return Direction.RIGHT
        elif key in ("q", "Q"):
            return None
        return None

    def render_board(self, game_state: GameState, score: int, status: GameStatus):
        """Render the game board using ASCII characters."""
        width = DEFAULT_CONFIG.board_width
        height = DEFAULT_CONFIG.board_height

        print("\033[2J\033[H", end="")

        board = [[" " for _ in range(width)] for _ in range(height)]

        food_pos = game_state.food.position
        board[food_pos.row][food_pos.col] = "*"

        snake_body = game_state.snake.body
        for i, pos in enumerate(snake_body):
            if i == 0:
                board[pos.row][pos.col] = "O"
            else:
                board[pos.row][pos.col] = "o"

        print("+" + "-" * width + "+")
        for row in board:
            print("|" + "".join(row) + "|")
        print("+" + "-" * width + "+")

        status_text = status.value.upper()
        print(f"\nScore: {score} | Status: {status_text} | Direction: {game_state.snake.current_direction.value}")

        print("\nControls: WASD or Arrow Keys to move, Q to quit")

    def get_user_input(self, on_input: Callable[[Direction], None]):
        """Listen for user input and call callback with direction."""
        key = self._get_key(timeout=0.1)
        if key:
            direction = self._parse_key(key)
            if direction:
                on_input(direction)


def run_game_loop(
    update_func: Callable[[Direction], GameState],
    render_func: Callable[[GameState, int, GameStatus], None],
    get_score: Callable[[], int],
    get_status: Callable[[], GameStatus],
):
    """
    Main game loop that coordinates UI with game logic.

    Args:
        update_func: Function to call with direction to update game state
        render_func: Function to render the current game state
        get_score: Function to get current score
        get_status: Function to get current game status
    """
    ui = CLIUI()
    ui.setup_terminal()

    try:
        current_state = None

        def input_handler(direction: Direction):
            nonlocal current_state
            current_state = update_func(direction)

        while True:
            if current_state is None:
                current_state = update_func(None)

            ui.render_board(current_state, get_score(), get_status())
            ui.get_user_input(input_handler)

    except KeyboardInterrupt:
        pass
    finally:
        ui.teardown_terminal()
