import sqlite3

db = sqlite3.connect("app.db")


def get_user(user_id):
    query = "SELECT * FROM users WHERE id = '" + user_id + "'"
    return db.execute(query).fetchone()
