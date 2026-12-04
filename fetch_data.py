def fetch_fuel_prices(region):
    fuel_data = {
        "dolnośląskie": {"PB95": "6.48 zł", "ON": "6.18 zł", "LPG": "3.15 zł"},
        "kujawsko-pomorskie": {"PB95": "6.46 zł", "ON": "6.16 zł", "LPG": "3.12 zł"},
        "lubelskie": {"PB95": "6.47 zł", "ON": "6.17 zł", "LPG": "3.13 zł"},
        "lubuskie": {"PB95": "6.49 zł", "ON": "6.19 zł", "LPG": "3.14 zł"},
        "łódzkie": {"PB95": "6.50 zł", "ON": "6.20 zł", "LPG": "3.15 zł"},
        "małopolskie": {"PB95": "6.55 zł", "ON": "6.25 zł", "LPG": "3.25 zł"},
        "mazowieckie": {"PB95": "6.50 zł", "ON": "6.20 zł", "LPG": "3.20 zł"},
        "opolskie": {"PB95": "6.45 zł", "ON": "6.15 zł", "LPG": "3.10 zł"},
        "podkarpackie": {"PB95": "6.52 zł", "ON": "6.22 zł", "LPG": "3.22 zł"},
        "podlaskie": {"PB95": "6.51 zł", "ON": "6.21 zł", "LPG": "3.21 zł"},
        "pomorskie": {"PB95": "6.53 zł", "ON": "6.23 zł", "LPG": "3.23 zł"},
        "śląskie": {"PB95": "6.45 zł", "ON": "6.15 zł", "LPG": "3.10 zł"},
        "świętokrzyskie": {"PB95": "6.54 zł", "ON": "6.24 zł", "LPG": "3.24 zł"},
        "warmińsko-mazurskie": {"PB95": "6.49 zł", "ON": "6.19 zł", "LPG": "3.14 zł"},
        "wielkopolskie": {"PB95": "6.50 zł", "ON": "6.20 zł", "LPG": "3.20 zł"},
        "zachodniopomorskie": {"PB95": "6.48 zł", "ON": "6.18 zł", "LPG": "3.15 zł"}
    }
    
    return fuel_data.get(region, {})


