from task00 import get_db
from task03 import display_categories, display_laureates, display_countries

db = get_db("localhost", 27017, "nobel_database")

display_categories(db)

display_laureates(db)

display_countries(db)