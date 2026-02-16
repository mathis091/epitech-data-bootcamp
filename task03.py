def get_departement_prices(df):
    avg_prices = df.groupby("Code INSEE du département")["Valeur foncière"].mean()

    result = {}
    for code, price in avg_prices.items():
        result[str(code)] = float(price)
    return dict(sorted(result.items()))