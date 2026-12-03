"""Execute a booking demonstration from the installed package."""

from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def main():
    movie = Movie("The Batman", 20)
    customer = Customer("John", 25)
    system = BookingSystem()
    print("Movie Ticket Booking System")
    print(f"Movie: {movie.title}; initial seats: {movie.available_seats}")
    print(f"Customer: {customer.name}; age: {customer.age}")
    result = system.book_ticket(customer, movie, 2)
    print(result["message"])
    print(f"Tickets booked: {result.get('tickets', 0)}")
    print(f"Seats remaining: {movie.available_seats}")
    return 0 if result["success"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
