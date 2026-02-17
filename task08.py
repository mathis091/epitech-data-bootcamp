import sqlite3

def french_prizes(db_name):
    con = sqlite3.connect(db_name)
    cur = con.cursor()

    cur.execute("""
        SELECT laureate.name
        FROM laureate
        JOIN country ON laureate.bornCountry_id = country.id
        WHERE country.code = 'FR'
        ORDER BY laureate.name 
    """)

    result = cur.fetchall()
    con.close()
    return [row[0] for row in result]