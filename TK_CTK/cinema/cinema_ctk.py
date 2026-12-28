from tkinter import messagebox
import customtkinter as ctk

from cinema_model import Cinema, Customer, Movie

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class CinemaCtkApp(ctk.CTk):
    def __init__(self, cinema: Cinema, customer: Customer):
        super().__init__()
        self.cinema = cinema
        self.customer = customer

        self.title(f"Cinema (CustomTkinter) - {self.cinema.name}")
        self.geometry("700x470")

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.lbl_customer = ctk.CTkLabel(
            self,
            text=f"Customer: {self.customer.name} | Balance: {self.customer.balance} toman",
            font=ctk.CTkFont(size=15, weight="bold"),
        )
        self.lbl_customer.grid(
            row=0, column=0, columnspan=2, padx=16, pady=(16, 8), sticky="w"
        )

        left_frame = ctk.CTkFrame(self)
        left_frame.grid(row=1, column=0, padx=(16, 8), pady=8, sticky="nsew")

        ctk.CTkLabel(
            left_frame, text="Movies", font=ctk.CTkFont(size=14, weight="bold")
        ).pack(pady=(12, 6))

        self.movie_titles = [
            f"{m.title} ({m.genre} - {m.price})" for m in self.cinema.movies
        ]
        self.movie_var = ctk.StringVar(
            value=self.movie_titles[0] if self.movie_titles else ""
        )
        self.movie_menu = ctk.CTkOptionMenu(
            left_frame, values=self.movie_titles, variable=self.movie_var, width=260
        )
        self.movie_menu.pack(pady=6)

        ctk.CTkLabel(left_frame, text="Seat Number:").pack(pady=(12, 4))
        self.entry_seat = ctk.CTkEntry(
            left_frame, placeholder_text="e.g. 15", width=260
        )
        self.entry_seat.pack(pady=4)

        self.btn_buy = ctk.CTkButton(
            left_frame, text="Buy Ticket", command=self.handle_buy, width=260
        )
        self.btn_buy.pack(pady=16)

        right_frame = ctk.CTkFrame(self)
        right_frame.grid(row=1, column=1, padx=(8, 16), pady=8, sticky="nsew")

        ctk.CTkLabel(
            right_frame, text="Tickets & Logs", font=ctk.CTkFont(size=14, weight="bold")
        ).pack(pady=(12, 6))

        self.txt_log = ctk.CTkTextbox(right_frame, width=300, height=320)
        self.txt_log.pack(padx=12, pady=(0, 12), fill="both", expand=True)

    def handle_buy(self):
        values = self.movie_menu.cget("values")
        current = self.movie_var.get()
        if current not in values:
            messagebox.showwarning("Selection", "Please select a movie.")
            return
        idx = values.index(current)
        movie = self.cinema.movies[idx]

        try:
            seat_number = int(self.entry_seat.get().strip())
        except ValueError:
            messagebox.showerror(
                "Invalid Input", "Please enter a valid integer seat number."
            )
            return

        ticket, message = self.customer.buy_ticket(movie, seat_number)
        if ticket is None:
            messagebox.showwarning("Purchase Failed", message)
            return

        self.lbl_customer.configure(
            text=f"Customer: {self.customer.name} | Balance: {self.customer.balance} toman"
        )
        self.txt_log.insert(
            "end",
            f"--- Ticket ---\n"
            f"Customer: {ticket.customer.name}\n"
            f"Movie: {ticket.movie.title}\n"
            f"Seat: {ticket.seat_number}\n"
            f"Price: {ticket.movie.price}\n"
            f"Status: {message}\n\n",
        )
        self.entry_seat.delete(0, "end")


def main():
    cinema = Cinema("iran")
    cinema.add_movie(Movie("spiderman", "action", 70000))
    cinema.add_movie(Movie("zootopia", "animation", 50000))
    cinema.add_movie(Movie("it", "horror", 80000))

    customer = Customer("ali afshar", 25, 100000)

    app = CinemaCtkApp(cinema, customer)
    app.mainloop()


if __name__ == "__main__":
    main()
