def display_French_NB(db):
    france = db.countries.find_one({"name": "France"})
    france_code = france.get("code", "")

    laureates = db.laureates.find({"bornCountryCode": france_code})
    
    french_laureates = []

    for laureate in laureates:
        firstname = laureate.get("firstname", "")
        surname = laureate.get("surname", "")

        if surname:
            full_name = f"{firstname} {surname}"
        else:
            full_name = firstname

        french_laureates.append(full_name)

    results = []

    for prize in db.prizes.find():
        laureates = prize.get("laureates", [])
        
        for laureate in laureates:
            firstname = laureate.get("firstname", "")
            surname = laureate.get("surname", "")

            if surname:
                full_name = f"{firstname} {surname}"
            else:
                full_name = firstname

            if full_name in french_laureates:
                year = prize.get("year", "")
                category = prize.get("category", "")

                results.append((year, category, full_name))
    
    sorted_results = sorted(results, key=lambda x: (x[0], x[1], x[2]))
    print(sorted_results)
    return sorted_results