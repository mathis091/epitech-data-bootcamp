import sqlite3

def prizes_by_category(db_name):
    con = sqlite3.connect(db_name)
    cur = con.cursor()

    cur.execute("")