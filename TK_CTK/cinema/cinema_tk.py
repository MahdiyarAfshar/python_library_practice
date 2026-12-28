import tkinter as tk
from tkinter import messagebox, ttk

from cinema_model import Cinema, Customer, Movie


class CinemaTkApp(tk.Tk):
    def __init__(self, cinema: Cinema, customer: Customer):
        super().__init__()
        self.cinema = cinema
        self.customer = customer

        self.title(f"Cinema (Tk) - {self.cinema.name}")
        self.geometry("700x470")

        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(1, weight=1)

        self.lbl_customer = ttk.Label(
            self,
            text=f"Customer: {self.customer.name} | Balance: {self.customer.balance} toman",
            font=("Segoe UI", 11, "bold"),
        )
        self.lbl_customer.grid(
            row=0, column=0, columnspan=2, padx=14, pady=(14, 8), sticky="w"
        )

        left_frame = ttk.LabelFrame(self, text="Movies", padding=12)
        left_frame.grid(row=1, column=0, padx=(14, 7), pady=8, sticky="nsew")

        self.movie_labels = [
            f"{m.title} ({m.genre} - {m.price})" for m in self.cinema.movies
        ]
        self.cmb_movies = ttk.Combobox(
            left_frame, values=self.movie_labels, state="readonly", width=32
        )
        if self.movie_labels:
            self.cmb_movies.current(0)
        self.cmb_movies.pack(pady=(4, 12), fill="x")

        ttk.Label(left_frame, text="Seat Number:").pack(anchor="w")
        self.entry_seat = ttk.Entry(left_frame, width=34)
        self.entry_seat.pack(pady=(4, 12), fill="x")

        self.btn_buy = ttk.Button(
            left_frame, text="Buy Ticket", command=self.handle_buy
        )
        self.btn_buy.pack(fill="x")

        right_frame = ttk.LabelFrame(self, text="Tickets & Logs", padding=12)
        right_frame.grid(row=1, column=1, padx=(7, 14), pady=8, sticky="nsew")

        self.txt_log = tk.Text(right_frame, wrap="word", width=36, height=18)
        scrollbar = ttk.Scrollbar(
            right_frame, orient="vertical", command=self.txt_log.yview
        )
        self.txt_log.configure(yscrollcommand=scrollbar.set)

        self.txt_log.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def handle_buy(self):
        idx = self.cmb_movies.current()
        if idx < 0:
            messagebox.showwarning("Selection", "Please select a movie.")
            return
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

        self.lbl_customer.config(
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
        self.txt_log.see("end")
        self.entry_seat.delete(0, "end")


def main():
    cinema = Cinema("iran")
    cinema.add_movie(Movie("spiderman", "action", 70000))
    cinema.add_movie(Movie("zootopia", "animation", 50000))
    cinema.add_movie(Movie("it", "horror", 80000))

    customer = Customer("ali afshar", 25, 100000)

    app = CinemaTkApp(cinema, customer)
    app.mainloop()


if __name__ == "__main__":
    main()
