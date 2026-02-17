import sqlite3

def create_database(db_path):
    con = sqlite3.connect(db_path)