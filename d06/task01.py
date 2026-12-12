def get_departments(df):
    department_list = list(df["Code INSEE du département"].astype(str).unique())
    return sorted(department_list)