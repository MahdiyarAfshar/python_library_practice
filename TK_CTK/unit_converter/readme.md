# Unit Converter (`tkinter` vs `customtkinter`)

A GUI unit conversion practice sharing a centralized conversion table and calculation logic across `tkinter` (`ttk`) and `customtkinter`.

## Project Structure

- `converter_data.py`: Conversion factors (`CONVERSION_DATA`), temperature conversion logic, and `convert_unit`
- `unit_tk.py`: Desktop GUI built with `tkinter` and `ttk` (uses `trace_add("write", ...)` for modern Tcl/Tk compatibility)
- `unit_ctk.py`: Desktop GUI built with `customtkinter`

## Prerequisites

- Python 3.x (`tkinter` is included with standard CPython installers)
- `customtkinter` (only required for `unit_ctk.py`):

```bash
pip install customtkinter