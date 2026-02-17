import sqlite3

def multiple_prizes(db_name):
    con = sqlite3.connect(db_name)
    cur = con.cursor()

    cur.execute("""
        SELECT laureate.name
        FROM laureate
        JOIN prize ON laureate.id = prize.laureate_id
        GROUP BY laureate.id
        HAVING COUNT(prize.id) > 1
        ORDER BY laureate.name
    """)
    
    result = cur.fetchall()
    con.close()
    return [row[0] for row in result]