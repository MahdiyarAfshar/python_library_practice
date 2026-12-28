from dataclasses import dataclass, field


@dataclass
class Person:
    name: str
    age: int


@dataclass
class Customer(Person):
    balance: int

    def buy_ticket(
        self, movie: "Movie", seat_number: int
    ) -> tuple["Ticket | None", str]:
        if seat_number in movie.reserved_seats:
            return None, f"Seat {seat_number} is already reserved."
        if self.balance < movie.price:
            return None, f"Insufficient balance. Price is {movie.price} toman."

        self.balance -= movie.price
        movie.reserved_seats.append(seat_number)
        ticket = Ticket(movie=movie, customer=self, seat_number=seat_number)
        return ticket, f"Ticket for {movie.title} purchased successfully."


@dataclass
class Movie:
    title: str
    genre: str
    price: int
    reserved_seats: list[int] = field(default_factory=list)


@dataclass
class Ticket:
    movie: Movie
    customer: Customer
    seat_number: int


@dataclass
class Cinema:
    name: str
    movies: list[Movie] = field(default_factory=list)

    def add_movie(self, movie: Movie) -> None:
        self.movies.append(movie)
