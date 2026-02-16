def get_towns(df, department = None):
    if department is not None:
        department_filtered = df[df["Code INSEE du département"].astype(str) == str(department)]

        if department not in df["Code INSEE du département"].astype(str).unique():
            return []
    else:
        department_filtered = df
    
    towns_df = department_filtered[["Nom de la commune", "Code INSEE de la commune"]].astype(str).drop_duplicates()

    towns_df = towns_df.sort_values("Code INSEE de la commune")
        
    town_list = []
        
    for index, row in towns_df.iterrows():
        town_list.append(
            {"name": row["Nom de la commune"], "insee_code": row["Code INSEE de la commune"]}
        )
            
    return town_list