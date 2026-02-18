import sqlite3

def peace_prizes(db_name):
    con = sqlite3.connect(db_name)
    cur = con.cursor()

    