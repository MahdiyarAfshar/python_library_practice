import customtkinter as ctk

from converter_data import CONVERSION_DATA, convert_unit

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class UnitConverterCtkApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Unit Converter (CustomTkinter)")
        self.geometry("480x310")
        self.resizable(False, False)

        categories = list(CONVERSION_DATA.keys())
        self.category_var = ctk.StringVar(value=categories[0])
        self.from_unit_var = ctk.StringVar()
        self.to_unit_var = ctk.StringVar()

        ctk.CTkLabel(self, text="Category:").grid(
            row=0, column=0, padx=14, pady=(18, 8), sticky="w"
        )
        self.menu_category = ctk.CTkOptionMenu(
            self,
            values=categories,
            variable=self.category_var,
            command=self.on_category_change,
            width=260,
        )
        self.menu_category.grid(
            row=0, column=1, columnspan=2, padx=14, pady=(18, 8), sticky="ew"
        )

        ctk.CTkLabel(self, text="From:").grid(
            row=1, column=0, padx=14, pady=8, sticky="w"
        )
        self.menu_from = ctk.CTkOptionMenu(
            self, values=[""], variable=self.from_unit_var, width=260
        )
        self.menu_from.grid(row=1, column=1, columnspan=2, padx=14, pady=8, sticky="ew")

        ctk.CTkLabel(self, text="To:").grid(
            row=2, column=0, padx=14, pady=8, sticky="w"
        )
        self.menu_to = ctk.CTkOptionMenu(
            self, values=[""], variable=self.to_unit_var, width=260
        )
        self.menu_to.grid(row=2, column=1, columnspan=2, padx=14, pady=8, sticky="ew")

        ctk.CTkLabel(self, text="Input:").grid(
            row=3, column=0, padx=14, pady=8, sticky="w"
        )
        self.entry_value = ctk.CTkEntry(self, placeholder_text="Enter value", width=155)
        self.entry_value.grid(row=3, column=1, padx=(14, 6), pady=8, sticky="ew")

        self.btn_convert = ctk.CTkButton(
            self, text="Convert", command=self.handle_convert, width=95
        )
        self.btn_convert.grid(row=3, column=2, padx=(6, 14), pady=8)

        self.lbl_result = ctk.CTkLabel(
            self, text="", font=ctk.CTkFont(size=14, weight="bold")
        )
        self.lbl_result.grid(row=4, column=0, columnspan=3, pady=(16, 8))

        self.update_unit_menus(categories[0])

    def on_category_change(self, category: str):
        self.update_unit_menus(category)

    def update_unit_menus(self, category: str):
        units = list(CONVERSION_DATA.get(category, {}).keys()) or [""]
        self.menu_from.configure(values=units)
        self.menu_to.configure(values=units)
        self.from_unit_var.set(units[0])
        self.to_unit_var.set(units[1] if len(units) > 1 else units[0])

    def handle_convert(self):
        try:
            value = float(self.entry_value.get().strip())
            from_u = self.from_unit_var.get()
            to_u = self.to_unit_var.get()
            result = convert_unit(self.category_var.get(), from_u, to_u, value)
            self.lbl_result.configure(text=f"{value} {from_u} = {result:.6g} {to_u}")
        except ValueError:
            self.lbl_result.configure(text="INVALID INPUT")


if __name__ == "__main__":
    UnitConverterCtkApp().mainloop()
