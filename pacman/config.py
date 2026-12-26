"""Load and check the game's configuration file."""

import json
import logging
from dataclasses import dataclass
from typing import Any

logger = logging.getLogger(__name__)

MIN_LEVELS = 10


class ConfigError(Exception):
    """A configuration problem that must stop the program."""


@dataclass(frozen=True)
class LevelConfig:
    """Settings for one level."""

    width: int
    height: int
    time_limit: float
    ghost_speed: float


@dataclass(frozen=True)
class GameConfig:
    """Settings for the whole game."""

    highscore_filename: str
    lives: int
    seed: int
    pacgum: int | None
    points_per_pacgum: int
    points_per_super_pacgum: int
    points_per_ghost: int
    frightened_time: float
    ghost_respawn_delay: float
    levels: tuple[LevelConfig, ...]


def blank_comments(text: str) -> str:
    """Replace comment lines with empty lines."""
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if line.strip().startswith("#"):
            lines[i] = ""
    return "\n".join(lines)


def read_config(path: str) -> dict[str, Any]:
    """Read the file and return its content as a dictionary."""
    try:
        with open(path, encoding="utf-8") as file:
            text = file.read()
    except (OSError, UnicodeDecodeError) as err:
        raise ConfigError(f"cannot read {path}: {err}") from err
    try:
        data = json.loads(blank_comments(text))
    except (ValueError, RecursionError) as err:
        raise ConfigError(f"invalid JSON in {path}: {err}") from err
    if not isinstance(data, dict):
        raise ConfigError(f"{path} must contain a JSON object")
    return data

def get_number(data: dict[str, Any], key: str, default: float,
               low: float, high: float) -> float:
    """Return a number between low and high, or the default."""
    if key not in data:
        logger.warning("%s is missing, using %s", key, default)
        return default
    value = data[key]
    is_number = isinstance(value, (int, float))
    if not is_number or isinstance(value, bool) or value != value:
        logger.warning("%s must be a number, using %s", key, default)
        return default
    if value < low or value > high:
        limit = low if value < low else high
        logger.warning("%s is out of range, using %s", key, limit)
        return limit
    return float(value)