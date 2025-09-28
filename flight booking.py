try:
    with open("flights.txt", "r") as flight_file:
        flights = {}
        for line in flight_file:
            flight_id, airplane_model, rows, cols = line.strip().split(" ")
            rows, cols = int(rows), int(cols)
            seats = [[None for _ in range(cols)] for _ in range(rows)]
            flights[flight_id] = {
                "airplane_model": airplane_model,
                "rows": rows,
                "cols": cols,
                "seats": seats
            }
except FileNotFoundError:
    print("The flights file is not found")

try:
    with open("booking.txt", "r") as booking_file:
        bookings = []
        for line in booking_file:
            parts = line.strip().split(" ")
            opcode = parts[0]
            if opcode == "BOOK":
                flight_id, name, surname, n_seat = parts[1], parts[2], parts[3], int(parts[4])
                bookings.append(("BOOK", flight_id, name, surname, n_seat))
            elif opcode == "CANCEL":
                flight_id, name, surname = parts[1], parts[2], parts[3]
                bookings.append(("CANCEL", flight_id, name, surname))
except FileNotFoundError:
    print("The booking file is not found")

for booking in bookings:
    if booking[0] == "BOOK":
        _, flight_id, name, surname, n_seat = booking
        full_name = f"{name} {surname}"
        flight = flights[flight_id]
        seats = flight["seats"]
        empty_seats = []
        if flight_id not in flights:
            print(f"{booking} - Invalid flight ID")
            continue

        for i in range(flight["rows"]):
            for j in range(flight["cols"]):
                if seats[i][j] is None:
                    empty_seats.append((i, j))
                if len(empty_seats) == n_seat:
                    break
            if len(empty_seats) == n_seat:
                break

        if len(empty_seats) == n_seat:
            for i, j in empty_seats:
                seats[i][j] = full_name
        else:
            print(f"BOOK {flight_id} {full_name} {n_seat} - Fail")

    elif booking[0] == "CANCEL":
        _, flight_id, name, surname = booking
        full_name = f"{name} {surname}"
        flight = flights[flight_id]
        seats = flight["seats"]
        for i in range(flight["rows"]):
            for j in range(flight["cols"]):
                if seats[i][j] == full_name:
                    seats[i][j] = None
for flight_id, info in flights.items():
    print(f"Flight {flight_id}:")
    seats = info["seats"]
    for i in range(len(seats)):
        for j in range(len(seats[0])):
            if seats[i][j] is not None:
                print(f"Seat ({i+1}, {j+1}): {seats[i][j]}")
