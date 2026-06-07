class Bus:

    def __init__(self, route, total_seats):
        # store bus details
        self.route = route
        self.total_seats = total_seats
        self.booked = {}

    def book_seat(self, seat, name):

        # check if seat is already booked
        if seat in self.booked:
            print("Seat already booked")
        else:
            self.booked[seat] = name

    def available_seats(self):
        # count remaining seats
        return self.total_seats - len(self.booked)

    def passenger_list(self):

        # show all booked seats
        for seat in self.booked:
            print("Seat", seat, "-", self.booked[seat])


bus = Bus("Kathmandu - Pokhara", 10)

# booking seats
bus.book_seat(3, "Ramila Shrestha")
bus.book_seat(7, "Deepak Gurung")
bus.book_seat(3, "Anita Rai")
bus.book_seat(1, "Prakash Magar")
bus.book_seat(7, "Suman Tamang")

print("Available Seats:", bus.available_seats())

print("Passenger List")
bus.passenger_list()