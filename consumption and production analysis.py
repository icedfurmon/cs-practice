try:
    with open("consumptions.txt", "r") as consumption_file:
        consumption_data = {}
        for line in consumption_file:
            part = line.strip().split(";")
            id = part[0]
            date, time = part[1], part[2]
            energy_consumption = float(part[3])
            key = (date, time)
            if id not in consumption_data:
                consumption_data[id] = {}
            consumption_data[id][key] = energy_consumption
except FileNotFoundError:
    print("Consumptions file is not found")

try:
    with open("systems.txt","r") as system_file:
        system_data={}
        for line in system_file:
            part=line.strip().split(";")
            id=part[0]
            system_size=part[1]
            efficiency=part[2]
            system_data[id]={
                "system_size":system_size,
                "efficiency":efficiency
            }
except FileNotFoundError:
    print("Systems file is not found")


try:
    with open("weather.txt","r") as weather_file:
        weather_data={}
        for line in weather_file:
            part=line.strip().split(";")
            data, time, ghi= part[0], part[1], float(part[2])
            key=(data, time)
            weather_data[key]=ghi
except FileNotFoundError:
    print("Weather file is not found")
ftotal_produced = 0
ftotal_consumed = 0
ftotal_self_consumed = 0
ftotal_fed_to_grid = 0
household_stats = {}

for house_id, time_series in consumption_data.items():
    system_info = system_data[house_id]
    size = float(system_info["system_size"])
    eff = float(system_info["efficiency"])

    total_produced = 0
    total_consumed = 0
    total_self_consumed = 0
    total_fed_to_grid = 0

    for (data, time), consumption in time_series.items():
        ghi = float(weather_data.get((data, time), 0))
        produced = size * eff * ghi
        self_consumed = min(consumption, produced)
        fed_to_grid = max(0, produced - consumption)

        total_produced += produced
        total_consumed += consumption
        total_self_consumed += self_consumed
        total_fed_to_grid += fed_to_grid

    household_stats[house_id] = {
        "produced": total_produced,
        "consumed": total_consumed,
        "self_consumed": total_self_consumed,
        "fed_to_grid": total_fed_to_grid,
        "self_consumption": (total_self_consumed / total_produced * 100) if total_produced else 0,
        "self_sufficiency": (total_self_consumed / total_consumed * 100) if total_consumed else 0
    }

    ftotal_consumed += total_consumed
    ftotal_produced += total_produced
    ftotal_self_consumed += total_self_consumed
    ftotal_fed_to_grid += total_fed_to_grid


top_self_consumption = sorted(
    household_stats.items(), 
    key=lambda item: item[1]["self_consumption"], 
    reverse=True
)[:3]

top_self_sufficiency = sorted(
    household_stats.items(), 
    key=lambda item: item[1]["self_sufficiency"], 
    reverse=True
)[:3]

print("\nAggregate report:")
print(f"Produced Energy: {total_produced:.2f} kWh")
print(f"Consumed Energy: {total_consumed:.2f} kWh")
print(f"Self-consumed Energy: {total_self_consumed:.2f} kWh")
print(f"Energy Fed into the Grid: {total_fed_to_grid:.2f} kWh")
print(f"Self-consumption Percentage: {(total_self_consumed / total_produced * 100):.2f}%")
print(f"Self-sufficiency Percentage: {(total_self_consumed / total_consumed * 100):.2f}%")

print("\nThe three households with the highest self-consumption are:", ", ".join([id for id, _ in top_self_consumption]))
print("The three households with the highest self-sufficiency are:", ", ".join([id for id, _ in top_self_sufficiency]))
