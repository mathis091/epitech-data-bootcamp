from task08 import get_monthly_activity
from task00 import make_dataframe

df = make_dataframe("./real_estate.csv")
print(get_monthly_activity(df, department="34", mutation_type="Echange"))