def display_data(voivodeships, data):
    print(f"\nAverage petrol prices — {voivodeships}:")
    if not data:
        print("No data available.")
    for petrol, price in data.items():
        print(f" • {petrol}: {price}")

