"""Logging setup for the game."""

import logging


def logcall() -> None:
    """Set up logging for the whole program."""
    logging.basicConfig(level=logging.INFO)
