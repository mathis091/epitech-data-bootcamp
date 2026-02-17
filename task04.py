def get_prices(
        df,
        department_code: str,
        town_code: str,
        r_min: int = 1,
        r_max: int = 10,
        s_min: float = 20.0,
        s_max: float = 200.0
):
    
    cols = ["Code INSEE du département", "Code INSEE de la commune", "Nombre de pièces principales", "Surface réelle du bâti", "Valeur foncière"]

    df_clean = df[cols].dropna()

    if department_code in df_clean["Code INSEE du département"].values:
        df_clean = df_clean[df_clean["Code INSEE du département"] == department_code]
    else:
        df_clean = df_clean

    if town_code in df_clean["Code INSEE de la commune"].values:
        df_clean = df_clean[df_clean["Code INSEE de la commune"] == town_code]
    else:
        df_clean = df_clean

    df_clean = df_clean[df_clean["Nombre de pièces principales"].between(r_min, r_max)]
    df_clean = df_clean[df_clean["Surface réelle du bâti"].between(s_min, s_max)]

    results = []

    for index, row in df_clean.iterrows():
        results.append({
            "department_code": str(row["Code INSEE du département"]),
            "town_code": str(row["Code INSEE de la commune"]),
            "rooms": int(row["Nombre de pièces principales"]),
            "surface": float(row["Surface réelle du bâti"]),
            "price": float(row["Valeur foncière"])
        })
    
    return {"prices": sorted(results, key=lambda x: x["price"])}