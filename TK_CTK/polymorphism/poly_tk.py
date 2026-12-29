import tkinter as tk
from tkinter import messagebox, ttk

from shapes import Circle, Rectangle, Shape


class PolymorphismTkApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Polymorphism Demo (Tk)")
        self.geometry("680x400")

        self.shapes: list[Shape] = []

        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        form = ttk.LabelFrame(self, text="Create Shape", padding=12)
        form.grid(row=0, column=0, padx=12, pady=12, sticky="nsew")

        ttk.Label(form, text="Type:").grid(row=0, column=0, sticky="w", pady=4)
        self.type_var = tk.StringVar(value="Circle")
        self.cmb_type = ttk.Combobox(
            form,
            values=["Circle", "Rectangle"],
            textvariable=self.type_var,
            state="readonly",
        )
        self.cmb_type.grid(row=0, column=1, sticky="ew", pady=4)

        self.entry_x = self._add_field(form, "X:", 1, "0")
        self.entry_y = self._add_field(form, "Y:", 2, "0")
        self.entry_a = self._add_field(form, "Radius / Width:", 3, "5")
        self.entry_b = self._add_field(form, "Height (Rect only):", 4, "4")

        ttk.Button(form, text="Add Shape", command=self.add_shape).grid(
            row=5, column=0, columnspan=2, sticky="ew", pady=(10, 4)
        )

        move_box = ttk.LabelFrame(
            self, text="Move All Shapes (Polymorphic)", padding=10
        )
        move_box.grid(row=6, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        self.entry_dx = self._add_field(move_box, "dx:", 0, "2")
        self.entry_dy = self._add_field(move_box, "dy:", 1, "3")
        ttk.Button(move_box, text="Move All", command=self.move_all).grid(
            row=2, column=0, columnspan=2, sticky="ew", pady=(6, 0)
        )

        out = ttk.LabelFrame(self, text="Output", padding=12)
        out.grid(row=0, column=1, padx=(0, 12), pady=12, sticky="nsew")

        self.txt_out = tk.Text(out, wrap="word")
        self.txt_out.pack(fill="both", expand=True)

    @staticmethod
    def _add_field(
        parent: ttk.LabelFrame, label: str, row: int, default: str
    ) -> ttk.Entry:
        ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w", pady=3)
        entry = ttk.Entry(parent)
        entry.insert(0, default)
        entry.grid(row=row, column=1, sticky="ew", pady=3)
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
    PolymorphismTkApp().mainloop()
