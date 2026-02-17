import sqlite3
from task00 import load_json

def insert_countries(json_file, db_path):
    data = load_json(json_file)
    
    countries = set()
    for laureate in data["laureates"]:
        for prize in laureate["prizes"]:
            countries.add(prize["category"])
    
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    
    for country in countries:
        cur.execute("INSERT INTO country (name) VALUES (?)", (country,))
    
    con.commit()
    con.close()