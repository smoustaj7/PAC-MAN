# Project Plan — Pac-Man (42)

**Team:** Souhaib and Ayoub

**Target:** finish by January 15, 2027, and by January 20 at the latest.

**Current state:** repository skeleton. Gameplay, tooling, and packaging still need implementation.

Build a playable Pac-Man game, test it on a school Linux machine, and prepare both teammates to explain and modify any module during the defense.

## Start here

- [ ] **Souhaib:** set up the virtual environment, dependencies, Makefile, linting, and CI.
- [ ] **Ayoub:** inspect the assigned A-Maze-ing package and document its API in `amazeing_notes.md`.
- [ ] **Together:** agree on configuration types, game events, and the `Game` interface.
- [ ] **Together:** settle the open decisions below and create an issue for each task.

**First checkpoint:** `make run` opens a window and both sides can develop against the agreed interfaces.

## Roadmap

Complete each playable checkpoint before adding polish. The setup checkpoint belongs at the start of phase 1.

| Phase | Souhaib — platform & UI | Ayoub — game logic | Checkpoint |
|---|---|---|---|
| 1. Foundations (Dec 26 – Jan 1) | Tooling and CI, config loader, graphics wrapper, window and main loop | Shared types, maze grid (handmade maze first), A-Maze-ing notes and loader | A window opens; a maze prints in the terminal with every spawn and dot reachable |
| 2. Playable level (Jan 2 – 7) | Sprites, maze and character drawing, keyboard input, HUD, "Coward" ghost | Movement, dots, base ghost and three personalities, collisions, lives, score, timer | Play one complete level |
| 3. Full game (Jan 8 – 12) | Main menu, instructions, highscore screen, end screens with name entry, cheat keys, first itch.io build | At least 10 levels, difficulty, cheat logic, highscore storage, pause screen | Complete game loop, from menu to saved highscore |
| 4. Ship and rehearse (Jan 13 – 15) | README (instructions, configuration, MLX table), timeline, final itch.io build | README (maze, implementation, highscores), `risks.md` | Acceptance checks pass; the itch.io download works on school Linux; both teammates rehearse the defense |

January 16 – 20 is spare time for slips and bug fixes.

### Who waits for whom

- **Before splitting up:** agree on `types.py`, the config fields, and the `Game` interface together.
- **Maze loader (Ayoub):** needs the assigned A-Maze-ing package. Use the handmade maze until it arrives.
- **Game screen (Souhaib):** uses `FakeGame` until the real `Game` works.
- **"Coward" ghost (Souhaib):** needs Ayoub's base ghost class.
- **Highscore and end screens (Souhaib):** need Ayoub's highscore storage.
- **Pause screen (Ayoub):** needs Souhaib's `SceneManager`.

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
