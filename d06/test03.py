from task00 import make_dataframe
from task03 import get_department_prices

df = make_dataframe("./real_estate.csv")
print(get_department_prices(df))