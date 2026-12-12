def display_multiple_laureates(db):
    laureates = db.laureates.find()
    
    results = []

    for laureate in laureates:
        wins = laureate.get("prizes")
        if len(wins) > 1:
            firstname = laureate.get("firstname", "")
            surname = laureate.get("surname", "")

            if surname:
                full_name = f"{firstname} {surname}"
            else:
                full_name = firstname

            results.append((full_name, len(wins)))

    sorted_results = sorted(results, key=lambda x: (x[0], x[1]))
    print(sorted_results)
    return sorted_results
