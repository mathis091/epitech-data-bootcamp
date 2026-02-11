import json
import os

def import_data(db, data_path: str):
    for filename in os.listdir(data_path):
        if filename.endswith(".json"):
            file_path = os.path.join(data_path, filename)
            collection_name = filename.split('.')[0]
            
            with open(file_path, 'r') as file:
                data = json.load(file)

            collection = db[collection_name]

            collection.insert_one(data)