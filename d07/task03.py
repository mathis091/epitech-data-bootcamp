import sqlite3
import json

def insert_categories(json_file, db_name):
    with open(json_file, "r") as f:
        data = json.load(f)
    
    categories = set()
    for laureate in data["laureates"]:
        for prize in laureate["prizes"]:
            categories.add(prize["category"])
    
    con = sqlite3.connect(db_name)
    cur = con.cursor()

    for category in sorted(categories):
        cur.execute("INSERT OR IGNORE INTO category (name) VALUES (?)", (category,))
    
    con.commit()
    con.close()