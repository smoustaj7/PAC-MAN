"""Application and main loop."""

from pacman.config import GameConfig
from .render.backend import WindowBackend


WINDOW_WIDTH = 1500
WINDOW_HEIGHT = 900


class App:
    """The game application: owns the window and runs the main loop."""

    def __init__(self, game_config: GameConfig) -> None:
        """Keep the configuration and prepare the window."""
        self.window = WindowBackend()
        self.config = game_config

    def run(self) -> None:
        """Run the main loop until the player quits."""
        try:
            self.window.open(
                WINDOW_WIDTH,
                WINDOW_HEIGHT,
                "Pac-Man"
                )
            while self.window.is_open:
                events = self.window.poll()
                for event in events:
                    if event == "quit" or event == "escape":
                        self.window.is_open = False
                self.window.clear()
                self.window.present()
        finally:
            self.window.close()
