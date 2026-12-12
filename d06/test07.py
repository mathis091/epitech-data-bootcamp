from task07 import get_price_per_sqm_stats
from task00 import make_dataframe

df = make_dataframe("./real_estate.csv")
print(get_price_per_sqm_stats(df, department="34", min_surface=100))