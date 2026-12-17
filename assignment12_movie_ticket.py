available_seats = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
booked_seats = []

def book_seat(available_seats, booked_seats):
    print("Available seats:", available_seats)

    seat = int(input("Enter which seat you want to book: "))

    if seat in available_seats:
        available_seats.remove(seat)
        booked_seats.append(seat)
        print("Seat booked successfully..")
    else:
        print("Seat is not availble")

    print("Available seats:", available_seats)


def cancel_booking(available_seats, booked_seats):
    print("Booked seats:", booked_seats)

    seat = int(input("Enter which seat you want to cancel: "))

    if seat in booked_seats:
        booked_seats.remove(seat)
        available_seats.append(seat)
        available_seats.sort()

        print("Booking cancelled successfully!")

    else:
        print("This seat is not booked")

    print("Available seats:", available_seats)


def display_seats(available_seats):
    print("Available seats:", available_seats)


print("Welcome to the Ticket Booking System")
while True:
    print("\nMenu")
    print("1. Book a seat")
    print("2. Cancel a booking")
    print("3. Display available seats")
    print("4. Exit")
    choice = int(input("Enter which operation you want to perform: "))

    if choice == 1:
        book_seat(available_seats, booked_seats)
    elif choice == 2:
        cancel_booking(available_seats, booked_seats)
    elif choice == 3:
        display_seats(available_seats)
    elif choice == 4:
        print("Thank you for using our system")
        break
    else:
        print("Invalid choice")

    