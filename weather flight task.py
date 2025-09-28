try:
    with open("flights.txt","r") as flights_file:
        flight_data={}
        for line in flights_file:
            parts=line.strip().split(";")
            flight_id=parts[0]
            city_destination=parts[1]
            number_passengers=int(parts[2])
            flight_data[flight_id]={"city_destination":city_destination, "number_passengers":number_passengers}
except FileNotFoundError:
    print("Flights file is not found")

try:
    with open("weather.txt", "r") as weather_file:
        weather_data={}
        for line in weather_file:
            part=line.strip().split(";")
            city=part[0]
            weather_condition=part[1]
            weather_data[city]={"weather_condition":weather_condition}
except FileNotFoundError:
    print("Weather file is not found")

total=0
count=0
for flight in flight_data.values():
    total += flight["number_passengers"]
    count += 1
average=total/count
print(f"\nAverage number of passengers: {average:.2f}")
print("\nRainy or Stormy flights code")
for flight_id, flight in flight_data.items():
    city = flight["city_destination"]
    weather_condition = weather_data[city]["weather_condition"]  
    if weather_condition in ("Rainy", "Stormy"):
        print(f"* {flight_id} to {city}: {weather_condition}")


city_passenger_count = {}

for flight in flight_data.values():
    city = flight["city_destination"]
    passengers = flight["number_passengers"]
    if city in city_passenger_count:
        city_passenger_count[city] += passengers
    else:
        city_passenger_count[city] = passengers

print("\nWeather conditions for cities with at least one flight traveling to:")
for city, total_passengers in city_passenger_count.items():
    weather_condition = weather_data[city]["weather_condition"]
    print(f"* {city}: {weather_condition}. {total_passengers} passengers arriving.")

            