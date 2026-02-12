from task00 import get_db
from task01 import import_data

db = get_db("localhost", 27017, "nobel_database")
import_data (db, "./data")
print(db.list_collection_names())