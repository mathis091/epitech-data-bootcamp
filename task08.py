import pandas as pd

def get_monthly_activity (
    df ,
    department = None ,
    mutation_type = None,
):
    df_clean = df.copy()

    df_clean["Date de la mutation"] = pd.to_datetime(df_clean["Date de la mutation"])
    
    df_clean["year"] = df_clean["Date de la mutation"].dt.year
    df_clean["month"] = df_clean["Date de la mutation"].dt.month

    if department is not None:
        df_clean = df_clean[df_clean["Code INSEE du département"].astype(str) == str(department)]

    if mutation_type is not None:
        df_clean = df_clean[df_clean["Nature de la mutation"].astype(str) == str(mutation_type)]

    group_by_month = df_clean.groupby(["year", "month"])

    results = []

    for (year, month), group in group_by_month:
        results.append({
            "year": int(year),
            "month": int(month),
            "transactions": int(group.count()["Date de la mutation"]),
            "average_price": float(f"{group['Valeur foncière'].mean():.2f}"),
            "total_value": float(f"{group['Valeur foncière'].sum():.2f}")
        })

    return results