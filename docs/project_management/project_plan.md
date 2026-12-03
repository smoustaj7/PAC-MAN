# Project Plan — Pac-Man (42)

**Team:** Souhaib and Ayoub

**Target:** four weeks from December 3, 2026; adjust to the actual deadline.

**Current state:** repository skeleton. Gameplay, tooling, and packaging still need implementation.

Build a playable Pac-Man game, test it on a school Linux machine, and prepare both teammates to explain and modify any module during the defense.

## Start here

- [ ] **Souhaib:** set up the virtual environment, dependencies, Makefile, linting, and CI.
- [ ] **Ayoub:** inspect the assigned A-Maze-ing package and document its API in `amazeing_notes.md`.
- [ ] **Together:** agree on configuration types, game events, and the `Game` interface.
- [ ] **Together:** settle the open decisions below and create an issue for each task.

**First checkpoint:** `make run` opens a window and both sides can develop against the agreed interfaces.

## Roadmap

Complete each playable checkpoint before adding polish. The setup checkpoint belongs at the start of the first week.

| Stage | Souhaib — platform & UI | Ayoub — game logic | Checkpoint |
|---|---|---|---|
| Week 1 | Config loader, rendering backend, input, initial art | Maze adapter, reachable tiles, player movement, dots | Walk through a generated maze and collect dots |
| Week 2 | Menus, HUD, pause, highscores | Ghosts, collisions, lives, score, timer | Play one complete level |
| Week 3 | End screens, name entry, packaging | At least 10 levels, progression, cheats | Complete game loop; itch.io download works on school Linux |
| Week 4 | Fix bugs, finish documentation | Fix bugs, finish documentation | Acceptance checks pass; both teammates rehearse the defense |

## What must ship

- **Gameplay:** three lives, arrows and WASD, four ghosts, power pellets, timed levels, pause/resume, and at least ten levels. Score never decreases; eaten ghosts return to their corners and respawn after 5–10 seconds.
- **Screens:** main menu, instructions, highscores, gameplay HUD, pause, game over, and victory. Both end screens accept a player name.
- **Persistence:** top ten scores, names up to ten alphanumeric/space characters, and safe recovery from missing or corrupted files.
- **Configuration:** `python3 pac-man.py config.json`, exactly one argument, commented JSON, validated values, and clear errors without tracebacks.
- **Delivery:** useful testing cheats, required Makefile targets, documented source, and a free, unlisted itch.io build reproducible during the defense.

The [implementation reference](implementation_reference.md) contains the full requirements, task IDs, API sketches, graphics restrictions, and test cases.

## Keep the architecture simple

| Location | Responsibility |
|---|---|
| `pacman/model/` | Pure Python rules, maze, movement, and ghost AI |
| `pacman/render/` | Graphics wrapper and sprites; the only place allowed to import `pygame` |
| `pacman/scenes/` | Screens and input routing; reads the model |
| `pacman/app.py` | Main loop and scene management |
| `pacman/config.py`, `highscores.py` | Configuration and saved scores |

Use Python 3.10-compatible code and `pygame-ce`. Every graphics call must follow the reference's MLX-equivalence restrictions. Use the assigned maze package unchanged, with `PERFECT=False`; use a fixed seed for level one and random seeds afterward. Place entities and dots only on reachable tiles.

## Decisions to settle together

Record the agreed answers in `decisions.md`; these are proposals, not final rules.

| Question | Proposed default |
|---|---|
| Timer expires? | Lose a life, reset the timer, keep the maze and remaining dots |
| Meaning of `pacgum`? | Optional dot limit; otherwise fill reachable corridors |
| Missing file or malformed JSON? | Clear error and exit code 1; invalid values get defaults/clamping and warnings |
| Fewer than ten configured levels? | Generate enough additional levels to reach ten |
| Highscore location? | Resolve the configured path relative to the config file |
| Cheat controls? | F1 toggles cheats; I/N/G/L/S/T activate helpers; show CHEAT in the HUD |

## How we work

Use one issue per task and small PRs (under 400 lines). The other teammate reviews each PR; require one approval and passing CI before squash merging. Use `feat/<area>-<topic>` or `fix/<topic>` branches and rebase on `main` daily.

A task is done when its behavior works, logic tests pass, type hints and docstrings are present, `make lint` passes, and relevant documentation is updated. Cross-test each other's features.

Share a short daily update: done, next, blocked. Each week, demo the checkpoint and explain or modify a module written by the other teammate. Track progress in `timeline.md`, decisions in `decisions.md`, and blockers in `blockers.md`; save a weekly board screenshot under `kanban/`.

Document significant AI assistance in README Resources and understand every submitted change. Finish required behavior before animations, extra effects, or extra cheats. Sound and a web build are outside this plan.
