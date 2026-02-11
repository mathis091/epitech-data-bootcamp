from task00 import get_db

db = get_db ("localhost", 27017, "nobel_database")
print (db.list_collection_names())