import sqlite3
import json

def insert_laureates(json_file, db_name):
    with open(json_file, "r") as f:
        data = json.load(f)
    
    con = sqlite3.connect(db_name)
    cur = con.cursor()
    
    for laureate in data["laureates"]:
        firstname = laureate.get('firstname', '')
        surname = laureate.get('surname', '')
        if surname:
            full_name = f"{firstname} {surname}"
        else:
            full_name = f"{firstname}"

        gender = laureate.get("gender", None)

        born = laureate.get("born", None)
        died = laureate.get("died", None)

        born_country_id = None
        cur.execute("SELECT id FROM country WHERE name = ?", (laureate.get("bornCountry", ""),))
        result = cur.fetchone()
        if result:
            born_country_id = result[0]

        died_country_id = None
        cur.execute("SELECT id FROM country WHERE name = ?", (laureate.get("diedCountry", ""),))
        result = cur.fetchone()
        if result:
            died_country_id = result[0]

        cur.execute("""
            INSERT INTO laureate (name, gender, born, died, bornCountry_id, diedCountry_id)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (full_name, gender, born, died, born_country_id, died_country_id))

    con.commit()
    con.close()