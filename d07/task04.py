import sqlite3
import json

def insert_countries(json_file, db_name):
    with open(json_file, "r") as f:
        data = json.load(f)
    
    countries = set()
    for laureate in data["laureates"]:
        birth_country = laureate.get("bornCountry", "")
        birth_code = laureate.get("bornCountryCode", "")

        death_country = laureate.get("diedCountry", "")
        death_code = laureate.get("diedCountryCode", "")

        if birth_country and birth_code:
            countries.add((birth_code, birth_country))
        if death_country and death_code:
            countries.add((death_code, death_country))
    
    con = sqlite3.connect(db_name)
    cur = con.cursor()

    existing_codes = {row[0] for row in cur.execute("SELECT code FROM country")}
    
    for country in sorted(countries):
        if country[0] not in existing_codes:
            cur.execute("INSERT INTO country (code, name) VALUES (?, ?)", country)
    
    con.commit()
    con.close()