import pandas as pd

def get_price_per_sqm_stats(
    df,
    department = None,
    property_type = None,
    min_surface = None,
    max_surface = None,
):
    df_clean = df.copy()

    df_clean = df_clean[df_clean["Surface réelle du bâti"] > 0]
    df_clean = df_clean[df_clean["Valeur foncière"] > 0]

    df_clean["price_per_sqm"] = df_clean["Valeur foncière"] / df_clean["Surface réelle du bâti"]

    if department is not None:
        df_clean = df_clean[df_clean["Code INSEE du département"].astype(str) == str(department)]
    
    if property_type is not None:
        df_clean = df_clean[df_clean["Type de local"].astype(str) == str(property_type)]
    
    if min_surface is not None:
        df_clean = df_clean[df_clean["Surface réelle du bâti"] >= min_surface]

    if max_surface is not None:
        df_clean = df_clean[df_clean["Surface réelle du bâti"] <= max_surface]

    group_by_department = df_clean.groupby("Code INSEE du département")["price_per_sqm"]
    
    result = []

    for department_code, group in group_by_department:
        values = {
            "department": str(department_code),
            "count": int(group.count()),
            "avg_price_per_sqm": float(group.mean()),
            "median_price_per_sqm": float(group.median()),
            "min_price_per_sqm": float(group.min()),
            "max_price_per_sqm": float(group.max())
        }
        result.append(values)

    return result