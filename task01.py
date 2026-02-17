import json

def display_info():
    with open("./nobels.json", "r") as f:
        data = json.load(f)
    
    categories = set()
    for laureate in data["laureates"]:
        for prize in laureate["prizes"]:
            categories.add(prize["category"])
    print(sorted(categories))

    full_names = []
    for laureate in data["laureates"]:
        firstname = laureate.get('firstname', '')
        surname = laureate.get('surname', '')

        if surname:
            full_name = f"{firstname} {surname}"
        else:
            full_name = f"{firstname}"
        
        full_names.append(full_name)
    print(sorted(full_names))

    countries = set()
    for laureate in data["laureates"]:
        birth_country = laureate.get("bornCountry", "")
        birth_code = laureate.get("bornCountryCode", "")

        if birth_country and birth_code:
            countries.add((birth_code, birth_country))
    print(sorted(countries))