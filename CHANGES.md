# AlienGame — Changes & Setup Log

## 1. Environment Setup
- Created a local Python virtual environment at `.venv/` using Python 3.12.10:
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\python.exe -m pip install pygame
  ```
- Installed `pygame` (`2.6.1`).

## 2. Code Changes

### `alien_invasion.py`
1. **Fixed 50% startup crash (`__init__`)**:
   - Changed `bgName = f"images//bg//{random.randint(0,5)}.png"` to `bgName = f"images//bg//{random.choice([1, 3, 4])}.png"` so it only loads existing background files (`1.png`, `3.png`, `4.png`) instead of missing `0.png`, `2.png`, or `5.png`.
2. **Fixed bullet collision & off-screen cleanup (`run_game`, `_fire_bullet`, `_update_bullets`)**:
   - Extracted `_update_bullets()` and called it every frame when `self.game_active` is `True`.
   - Moved off-screen bullet removal (`bullet.rect.bottom <= 0`) and `self._check_bullet_alien_collisions()` out of `_fire_bullet()` into `_update_bullets()` so bullets collide with aliens and clean up continuously instead of only when `SPACE` is pressed.
3. **Fixed title-screen `SPACE` behavior (`_check_events`)**:
   - When `not self.game_active`, only `_check_play_button(event)` and `K_q` quit are handled, preventing a phantom shot sound/bullet when pressing `SPACE` to start.
4. **Fixed final-hit heart display (`_ship_hit`)**:
   - Decremented `self.stats.ships_left` and called `self.sb.prep_ships()` before checking `self.stats.ships_left > 0`, and played `self.boom` on game over so all heart icons clear on the 3rd hit.

### `bullet.py`
- Replaced the hardcoded `pygame.Rect(0, 0, 127, 123)` with `self.bullet_img.get_rect()` after `pygame.transform.rotozoom(...)` so the hitbox matches each rotated bullet sprite.

### `ship.py`
- Changed `f"images\ships\s{random.choice([11,22,33,44,55])}.png"` to `f"images/ships/s{random.choice([11,22,33,44,55])}.png"` to eliminate `SyntaxWarning: invalid escape sequence '\s'` on Python 3.12+.

## 3. How to Run
Run from the project root (`E:\Python\My Python Projects\AlienGame`):
```powershell
.\.venv\Scripts\python.exe alien_invasion.py
```

### Controls
- `SPACE`: Start game / Fire bullet
- `Left` / `Right` Arrow: Move ship
- `Q`: Quit game
