# Tic-Tac-Toe (`numpy` + `customtkinter`)

A desktop Tic-Tac-Toe game separating the `numpy` board logic from a `customtkinter` interface.

## Features

- Matrix-based board state and win/draw detection using `numpy` (`row_sums`, `col_sums`, diagonals)
- Dark-themed `customtkinter` UI with a segmented mode selector and reset button
- Two-player mode and random computer opponent mode
- End-of-game notification via `tkinter.messagebox`

## Prerequisites

- Python 3.x (`tkinter` is included with standard CPython installers)
- `numpy` and `customtkinter`:

```bash
pip install numpy customtkinter