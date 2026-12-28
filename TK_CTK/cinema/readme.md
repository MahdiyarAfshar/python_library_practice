# Cinema Ticket Booking (`tkinter` vs `customtkinter`)

An object-oriented cinema ticket booking practice comparing standard `tkinter` (`ttk`) with `customtkinter` while sharing a single domain model layer.

## Project Structure

- `cinema_model.py`: Domain models (`Person`, `Customer`, `Movie`, `Ticket`, `Cinema`) decoupled from UI rendering
- `cinema_tk.py`: Desktop GUI built with `tkinter` and `ttk`
- `cinema_ctk.py`: Modernized desktop GUI built with `customtkinter`

## Prerequisites

- Python 3.x (`tkinter` is included with standard CPython installers)
- `customtkinter` (only required for `cinema_ctk.py`):

```bash
pip install customtkinter