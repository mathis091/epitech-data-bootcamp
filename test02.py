from task00 import make_dataframe
from task02 import get_towns

df = make_dataframe("./real_estate.csv")
print(get_towns(df, department="La Réunion"))