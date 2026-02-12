def display_all_NP(db):
    countries = []
    categories = []

    countries_list = db.countries.distinct("name")
    countries_sorted = sorted(countries_list, key=lambda x: x.lower())
    countries.extend(countries_sorted)

    categories_list = db.prizes.distinct("category")
    categories_sorted = sorted(categories_list, key=lambda x: x.lower())
    categories.extend(categories_sorted)

    matrix = []

    for country in countries:
        row = []
        for category in categories:
            row.append(0)
        matrix.append(row)
    
    print(matrix)