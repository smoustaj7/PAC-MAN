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


def get_int(data: dict[str, Any], key: str, default: int,
            low: int, high: int) -> int:
    """Return a whole number between low and high, or the default."""
    if isinstance(data.get(key), float):
        logger.warning("%s must be a whole number, using %s", key, default)
        return default
    return int(get_number(data, key, default, low, high))


def get_filename(data: dict[str, Any], key: str, default: str) -> str:
    """Return a text value that isn't empty, or the default."""
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        logger.warning("%s is missing or invalid, using %s", key, default)
        return default
    return value


def build_levels(data: dict[str, Any]) -> tuple[LevelConfig, ...]:
    """Build every level and add the missing ones up to MIN_LEVELS."""
    max_time = get_number(data, "level_max_time", 90, 10, 600)
    raw = data.get("level")
    if not isinstance(raw, list):
        logger.warning("level must be a list, using built-in levels")
        raw = []
    levels = []
    for i in range(max(len(raw), MIN_LEVELS)):
        size = min(15 + i, 30)
        speed = min(4 + 0.25 * i, 10)
        if i < len(raw) and isinstance(raw[i], dict):
            item = raw[i]
            levels.append(LevelConfig(
                width=get_int(item, "width", size, 10, 30),
                height=get_int(item, "height", size, 10, 30),
                time_limit=get_number(item, "time_limit", max_time, 10, 600),
                ghost_speed=get_number(item, "ghost_speed", speed, 1, 10),
            ))
        else:
            logger.warning("level %d: using built-in settings", i + 1)
            levels.append(LevelConfig(size, size, max_time, speed))
    return tuple(levels)


def load_config(path: str) -> GameConfig:
    """Read, check and return the whole configuration."""
    data = read_config(path)
    pacgum = None
    if "pacgum" in data:
        pacgum = get_int(data, "pacgum", 42, 1, 10000)
    return GameConfig(
        highscore_filename=get_filename(
            data, "highscore_filename", "highscores.json"),
        lives=get_int(data, "lives", 3, 1, 10),
        seed=get_int(data, "seed", 42, 0, 2**31 - 1),
        pacgum=pacgum,
        points_per_pacgum=get_int(
            data, "points_per_pacgum", 10, 0, 10000),
        points_per_super_pacgum=get_int(
            data, "points_per_super_pacgum", 50, 0, 10000),
        points_per_ghost=get_int(
            data, "points_per_ghost", 200, 0, 10000),
        frightened_time=get_number(data, "frightened_time", 8, 1, 30),
        ghost_respawn_delay=get_number(
            data, "ghost_respawn_delay", 5, 5, 10),
        levels=build_levels(data),
    )
