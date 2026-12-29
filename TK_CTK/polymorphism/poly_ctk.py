from tkinter import messagebox
import customtkinter as ctk

from shapes import Circle, Rectangle, Shape

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class PolymorphismCtkApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Polymorphism Demo (CustomTkinter)")
        self.geometry("720x430")

        self.shapes: list[Shape] = []

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        left = ctk.CTkFrame(self)
        left.grid(row=0, column=0, padx=14, pady=14, sticky="nsew")

        ctk.CTkLabel(
            left, text="Create Shape", font=ctk.CTkFont(size=15, weight="bold")
        ).pack(pady=(12, 6))

        self.type_var = ctk.StringVar(value="Circle")
        ctk.CTkOptionMenu(
            left, values=["Circle", "Rectangle"], variable=self.type_var
        ).pack(pady=6)

        self.entry_x = self._make_entry(left, "x (e.g. 0)", "0")
        self.entry_y = self._make_entry(left, "y (e.g. 0)", "0")
        self.entry_a = self._make_entry(left, "radius or width", "5")
        self.entry_b = self._make_entry(left, "height (Rectangle only)", "4")

        ctk.CTkButton(left, text="Add Shape", command=self.add_shape).pack(
            pady=(10, 12)
        )

        ctk.CTkLabel(
            left,
            text="Move All (Polymorphic)",
            font=ctk.CTkFont(size=13, weight="bold"),
        ).pack(pady=(4, 4))
        self.entry_dx = self._make_entry(left, "dx", "2")
        self.entry_dy = self._make_entry(left, "dy", "3")
        ctk.CTkButton(left, text="Move All", command=self.move_all).pack(pady=(8, 12))

        right = ctk.CTkFrame(self)
        right.grid(row=0, column=1, padx=(0, 14), pady=14, sticky="nsew")

        ctk.CTkLabel(
            right, text="Shapes Output", font=ctk.CTkFont(size=15, weight="bold")
        ).pack(pady=(12, 6))
        self.txt_out = ctk.CTkTextbox(right)
        self.txt_out.pack(padx=12, pady=(0, 12), fill="both", expand=True)

    @staticmethod
    def _make_entry(
        parent: ctk.CTkFrame, placeholder: str, default: str
    ) -> ctk.CTkEntry:
        entry = ctk.CTkEntry(parent, placeholder_text=placeholder, width=240)
        entry.insert(0, default)
        entry.pack(pady=4)
        return entry

    def add_shape(self):
        try:
            x = float(self.entry_x.get().strip())
            y = float(self.entry_y.get().strip())
            a = float(self.entry_a.get().strip())
            if self.type_var.get() == "Circle":
                shape: Shape = Circle(x, y, a)
            else:
                b = float(self.entry_b.get().strip())
                shape = Rectangle(x, y, a, b)
        except ValueError as exc:
            messagebox.showerror("Invalid Input", str(exc))
            return

        self.shapes.append(shape)
        self.render_shapes()

    def move_all(self):
        try:
            dx = float(self.entry_dx.get().strip())
            dy = float(self.entry_dy.get().strip())
        except ValueError:
            messagebox.showerror("Invalid Input", "dx and dy must be numbers.")
            return

        for shape in self.shapes:
            shape.move(dx, dy)
        self.render_shapes()

    def render_shapes(self):
        self.txt_out.delete("1.0", "end")
        for idx, shape in enumerate(self.shapes, start=1):
            self.txt_out.insert("end", f"{idx}. {shape.summary()}\n")


if __name__ == "__main__":
    PolymorphismCtkApp().mainloop()
