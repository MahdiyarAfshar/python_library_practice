import tkinter as tk
from tkinter import ttk

from converter_data import CONVERSION_DATA, convert_unit


class UnitConverterTkApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Unit Converter (Tk)")
        self.geometry("450x260")
        self.resizable(False, False)

        categories = list(CONVERSION_DATA.keys())
        self.category_var = tk.StringVar(value=categories[0])
        self.from_unit_var = tk.StringVar()
        self.to_unit_var = tk.StringVar()

        pad = {"padx": 10, "pady": 6}

        ttk.Label(self, text="Category:").grid(row=0, column=0, sticky="w", **pad)
        self.cmb_category = ttk.Combobox(
            self,
            values=categories,
            textvariable=self.category_var,
            state="readonly",
            width=26,
        )
        self.cmb_category.grid(row=0, column=1, columnspan=2, sticky="ew", **pad)

        ttk.Label(self, text="From:").grid(row=1, column=0, sticky="w", **pad)
        self.cmb_from = ttk.Combobox(
            self, textvariable=self.from_unit_var, state="readonly", width=26
        )
        self.cmb_from.grid(row=1, column=1, columnspan=2, sticky="ew", **pad)

        ttk.Label(self, text="To:").grid(row=2, column=0, sticky="w", **pad)
        self.cmb_to = ttk.Combobox(
            self, textvariable=self.to_unit_var, state="readonly", width=26
        )
        self.cmb_to.grid(row=2, column=1, columnspan=2, sticky="ew", **pad)

        ttk.Label(self, text="Input:").grid(row=3, column=0, sticky="w", **pad)
        self.entry_value = ttk.Entry(self, width=16)
        self.entry_value.grid(row=3, column=1, sticky="ew", **pad)

        ttk.Button(self, text="Convert", command=self.handle_convert).grid(
            row=3, column=2, **pad
        )

        self.lbl_result = ttk.Label(self, text="", font=("Segoe UI", 10, "bold"))
        self.lbl_result.grid(row=4, column=0, columnspan=3, pady=(12, 4))

        self.category_var.trace_add("write", self.update_unit_menus)
        self.update_unit_menus()

    def update_unit_menus(self, *_args):
        units = list(CONVERSION_DATA.get(self.category_var.get(), {}).keys())
        self.cmb_from["values"] = units
        self.cmb_to["values"] = units
        if units:
            self.from_unit_var.set(units[0])
            self.to_unit_var.set(units[1] if len(units) > 1 else units[0])

    def handle_convert(self):
        try:
            value = float(self.entry_value.get().strip())
            from_u = self.from_unit_var.get()
            to_u = self.to_unit_var.get()
            result = convert_unit(self.category_var.get(), from_u, to_u, value)
            self.lbl_result.config(text=f"{value} {from_u} = {result:.6g} {to_u}")
        except ValueError:
            self.lbl_result.config(text="INVALID INPUT")


if __name__ == "__main__":
    UnitConverterTkApp().mainloop()
