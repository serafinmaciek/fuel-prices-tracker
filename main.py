from fetch_data import fetch_fuel_prices
from display import display_data

def main():
    voivodeships = [
        "dolnośląskie", "kujawsko-pomorskie", "lubelskie", "lubuskie", "łódzkie",
        "małopolskie", "mazowieckie", "opolskie", "podkarpackie", "podlaskie",
        "pomorskie", "śląskie", "świętokrzyskie", "warmińsko-mazurskie",
        "wielkopolskie", "zachodniopomorskie"
    ]

    print("Choose a voivodeship:")
    for i, w in enumerate(voivodeships, 1):
        print(f"{i}. {w}")

    choice = None
    while choice not in range(1, len(voivodeships) + 1):
        try:
            choice = int(input("Enter the number: "))
        except ValueError:
            pass

    chosen_voivodeship = voivodeships[choice - 1]
    prices = fetch_fuel_prices(chosen_voivodeship)
    display_data(chosen_voivodeship, prices)

if __name__ == "__main__":
    main()
