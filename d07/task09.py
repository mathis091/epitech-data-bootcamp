import sqlite3

def peace_prizes(db_name):
    con = sqlite3.connect(db_name)
    cur = con.cursor()

    cur.execute("""
        SELECT prize.year, prize.motivation
        FROM prize
        JOIN category ON prize.category_id = category.id
        WHERE category.name = 'peace'
        GROUP BY prize.year, prize.motivation
        HAVING COUNT(DISTINCT prize.laureate_id) = 2
        ORDER BY prize.year ASC
    """)

    results = cur.fetchall()
    con.close()

    return results