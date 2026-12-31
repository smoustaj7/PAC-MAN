"""Entry point of the Pac-Man game."""

from pacman.log import logcall
import sys
from pacman.config import ConfigError, load_config
from pacman.app import App
from pacman.render.backend import BackendError


def main() -> int:
    """Check the arguments, load the configuration and start the game."""
    logcall()
    if len(sys.argv) != 2 or not sys.argv[1].endswith('.json'):
        print("Usage: python pac-man.py <config.json>")
        return 1
    try:
        game_config = load_config(sys.argv[1])
    except ConfigError as e:
        print(f"Error: {e}")
        return 1
    app = App(game_config)
    try:
        app.run()
    except BackendError as e:
        print(f"Error: {e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
