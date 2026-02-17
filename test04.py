from task00 import make_dataframe
from task04 import get_prices

df = make_dataframe("./real_estate.csv")
# print(get_prices(df, "34", "34057", 4, 5, s_min=150, s_max=500))
print(get_prices(df, "34", "34057"))