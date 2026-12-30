# Turtle Practice Guide

Educational notes and walkthroughs for the scripts inside the `turtle/` directory of **Python Library Practice**, converted from notebooks into standalone Python modules.

## Scripts Overview

| File | Purpose | Key Concepts |
| :--- | :--- | :--- |
| `flower.py` | Draws a layered flower with stem, leaves, petals, and center |  helper functions, `penup`/`pendown`, `begin_fill`/`end_fill`, `__main__` guard |
| `star.py` | Draws a color-cycled geometric star rosette on a black canvas | Modulo color indexing, `speed(0)`, angle offsets, `turtle.done()` |
| `turtle_game.py` | Interactive keyboard mini-game with target respawning and score HUD | `dataclasses`, `random`, `ontimer` frame loop, boundary clamping, safe exit handling |
| `turtle_test.py` | Minimal sanity-check script drawing a square | `Turtle()` setup, `forward()`, `right()`, `turtle.done()` |

---

## 1. `flower.py`

### Logic & Structure
- `draw_petal(pen, radius, angle)` — Fills a petal shape using two opposing circular arcs.
- `draw_stem(pen, start_y)` — Traces the stem and records `stem_points` so leaves can anchor along it.
- `draw_leaf(pen, x, y, heading, radius, angle)` — Positions the pen and reuses `draw_petal` to draw a leaf.
- `main()` — Configures the white screen, draws the stem and leaves behind the flower, renders 6 petals, adds the center disk, hides the turtle, and calls `turtle.done()`.

### Suggested Improvements
- Add docstrings to the helper functions.
- Guard or document the `stem_points[10]` and `stem_points[16]` index assumptions.

---

## 2. `star.py`

### Logic & Structure
- Creates a `black` screen and a `Turtle` instance with `speed(0)`.
- Cycles through `["cyan", "magenta", "yellow", "lime"]` using `i % len(colors)` across 72 iterations.
- Moves forward `120` units, turns `144` degrees, and adds a `5`-degree shift per iteration before calling `turtle.done()`.

### Suggested Improvements
- Wrap the drawing logic in `main()` under `if __name__ == "__main__":`.
- Call `hideturtle()` before `turtle.done()` to avoid leaving the cursor over the pattern.

---

## 3. `turtle_game.py`

### Logic & Structure
- `GameConfig` — Frozen dataclass holding dimensions, step size, arena bounds, spawn range, collision distance, and frame delay.
- `TargetGame` — Encapsulates `score`, `running`, `screen`, `player`, `target`, and `hud` (`tracer(0)` for manual frame updates).
- `_bind_events()` — Connects `Up`, `Down`, `Left`, and `Right` handlers and hooks window close (`WM_DELETE_WINDOW`) to `stop()`.
- `move_*()` — Clamps next coordinates with `min`/`max` against `boundary`.
- `_tick()` & `run()` — Uses `ontimer` instead of a blocking `while True` loop, respawns the target on collision, updates the score HUD, and catches `turtle.Terminator` on exit.

### Suggested Improvements
- Keep a short variable/method trace table if teaching beginners directly from the file.

---

## 4. `turtle_test.py`

### Logic & Structure
- Creates a `Turtle` with `speed(3)`, repeats `forward(100)` and `right(90)` four times to draw a square, and finishes with `turtle.done()`.

### Suggested Improvements
- Treat it explicitly as a smoke test or move it under an `examples/` note if you want only showcase scripts at the top level.

---

## Running & Git Notes

```bash
python turtle/flower.py
python turtle/star.py
python turtle/turtle_game.py
python turtle/turtle_test.py
