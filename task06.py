import sqlite3
import json

def insert_prizes(json_file, db_name):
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

        for prize in laureate["prizes"]:

            laureate_id = None
            cur.execute("SELECT id FROM laureate WHERE name = ?", (full_name,))
            result = cur.fetchone()
            if result:
                laureate_id = result[0]

            category_id = None
            cur.execute("SELECT id FROM category WHERE name = ?", (prize["category"],))
            result = cur.fetchone()
            if result:
                category_id = result[0]

            year = prize.get("year", None)

            motivation = prize.get("motivation", None)
            
            affiliation_country_id = None
            affiliations = prize.get("affiliations", [])

            if len(affiliations) > 0:
                first = affiliations[0]
                if isinstance(first, dict) and first:
                    affiliation_country = first.get("country", "")
                    if affiliation_country:
                        cur.execute("SELECT id FROM country WHERE name = ?", (affiliation_country,))
                        result = cur.fetchone()
                        if result:
                            affiliation_country_id = result[0]

            cur.execute("""
                INSERT INTO prize (laureate_id, category_id, year, motivation, affiliation_id)
                VALUES (?, ?, ?, ?, ?)
            """, (laureate_id, category_id, year, motivation, affiliation_country_id))

    con.commit()
    con.close()