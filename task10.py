import sqlite3

def prizes_by_category(db_name):
    con = sqlite3.connect(db_name)
    cur = con.cursor()

    cur.execute("SELECT id, code FROM country ORDER BY code ASC")
    countries = cur.fetchall()

    cur.execute("SELECT id, name FROM category ORDER BY name ASC")
    categories = cur.fetchall()

    matrix = []
    for country_id, country_code in countries:
        row = []
        for category_id, category_name in categories:
            cur.execute("""
                SELECT COUNT(DISTINCT prize.id)
                FROM prize
                JOIN laureate on prize.laureate_id = laureate.id
                WHERE laureate.bornCountry_id = ?
                AND prize.category_id = ?
            """, (country_id, category_id))
            count = cur.fetchone()[0]
            row.append(count)
        matrix.append(row)

    con.close()
    return matrix