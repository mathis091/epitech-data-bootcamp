import sqlite3
from task00 import load_json

def insert_countries(json_file, db_path):
    data = load_json(json_file)
    
    countries = set()
    for laureate in data["laureates"]:
        birth_country = laureate.get("bornCountry", "")
        birth_code = laureate.get("bornCountryCode", "")

        death

        if birth_country and birth_code:
            countries.add((birth_code, birth_country))
    
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    
    for country in countries:
        cur.execute("INSERT INTO country (name) VALUES (?)", (country,))
    
    con.commit()
    con.close()