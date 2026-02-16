def get_towns(df, department = None):
    if department is not None:
        if department not in df["Nom du département"].astype(str).unique():
            return []
    
        department_filtered = df[df["Nom du département"].astype(str) == str(department)]
        department_filtered = department_filtered[["Nom de la commune", "Code INSEE de la commune"]].drop_duplicates()
        department_filtered = department_filtered.sort_values("Code INSEE de la commune")
        
        town_list = []
        
        for index, row in department_filtered.iterrows():
            town_list.append(
                {"name": row["Nom de la commune"], "code": row["Code INSEE de la commune"]}
            )
            
        return town_list
    else:
        town_list = list(df["Nom de la commune"].astype(str).unique())
        return town_list