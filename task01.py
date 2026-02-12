import json
import os
from task00 import get_db


def import_data(db, data_path: str):
    for filename in os.listdir(data_path):
        if filename.endswith(".json"):
            file_path = os.path.join(data_path, filename)
            
            with open(file_path, 'r') as file:
                data = json.load(file)

            collection_name = next(iter(data.keys()))
            documents = data[collection_name]
            collection = db[collection_name]

            if isinstance(documents, list):
                collection.insert_many(documents)
            else:
                collection.insert_one(documents)

if __name__ == "__main__":
    db = get_db(host="localhost", port=27017, db_name="nobel_database")
    
    data_path = "./data"
    import_data(db, data_path)
    print(db.list_collection_names())