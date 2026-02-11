from pymongo import MongoClient

def get_db(host: str, port: int, user: str, password: str, db_name: str):
    client = MongoClient(host=host, port=port, username=user, password=password)
    
    db = client[db_name]
    
    return db