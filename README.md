# Alien Invasion

A classic 2D arcade space shooter built with **Python** and **Pygame**. Defend against waves of UFOs with randomized backgrounds, ships, and colorful laser shots while tracking your score, high score, level, and remaining lives.

## Screenshots

### Title Screen
![Title Screen](screenshots/title.png)

### Gameplay
![Gameplay](screenshots/gameplay.png)

![Gameplay - Rocket Ship](screenshots/gameplay_2.png)

![Gameplay - Fighter Ship & Earth Orbit](screenshots/gameplay_3.png)

## Features
- **Randomized visuals each run:** Random space background (`images/bg/`), player ship (`images/ships/`), UFO variants, and colorful laser shots (`images/shots/`).
- **Sound effects & music:** Looping background music, laser shot, explosion, and level-up audio (`sound/`).
- **HUD & progression:** Displays remaining lives (3 hearts), current level, score, and session high score using a retro pixel font (`04B_19.TTF`).
- **Increasing difficulty:** Each cleared wave levels up and increases ship, bullet, alien speed, and alien point values.

## Controls

| Key | Action |
| --- | --- |
| `Space` | Start game / Fire laser |
| `Left` / `Right` Arrow | Move ship left / right |
| `Q` | Quit game |

## Getting Started

### Prerequisites
- Python 3.10+ (tested on Python 3.12.10)
- `pygame` (`2.6.1`)

### Installation & Run
Run from the project root directory:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install pygame
.\.venv\Scripts\python.exe alien_invasion.py
```

## Project Structure

```text
AlienGame/
├── alien_invasion.py   # Main game loop, event handling, and collision logic
├── alien.py            # Alien UFO sprite and movement
├── bullet.py           # Player laser projectile sprite
├── button.py           # Start screen prompt rendering
├── game_stats.py       # Score, high score, level, and lives tracking
├── scoreboard.py       # HUD rendering (score, high score, level, hearts)
├── settings.py         # Static and dynamic game settings
├── ship.py             # Player ship sprite and controls
├── images/             # Backgrounds, ships, UFOs, hearts, and shot sprites
├── sound/              # Background music and sound effects
├── screenshots/        # Screenshots used in README
├── 04B_19.TTF          # Retro arcade font
└── CHANGES.md          # Setup and bug-fix changelog
```
