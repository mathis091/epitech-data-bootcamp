import sqlite3
from task00 import load_json

def insert_categories(json_file, db_path):
    data = load_json(json_file)
    
    categories = set()
    for laureate in data["laureates"]:
        for prize in laureate["prizes"]:
            categories.add(prize["category"])
    
    con = sqlite3.connect(db_path)
    cur = con.cursor()

    for category in categories:
        cur.execute("INSERT INTO category (name) VALUES (?)", (category,))
    
    con.commit()
    con.close()