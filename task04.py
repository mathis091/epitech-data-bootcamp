def display_shared_peace_NP(db):
    
    prizes = db.prizes.find({"category": "peace"})

    results = []

    for prize in prizes:
        laureates = prize.get("laureates", [])
        if len(laureates) == 2:
            names = []
            nobel_year = prize.get("year", "")

            for laureate in laureates:
                firstname = laureate.get("firstname", "")
                surname = laureate.get("surname", "")
                full_name = f"{firstname} {surname}".strip()

                names.append(full_name)

            results.append((nobel_year, names))
            
    results.sort(key=lambda x: (x[0], x[1][0], x[1][1]))

    print(results)
    return results      