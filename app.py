import os
import sqlite3

# NOTE: intentionally hardcoded for sample/test purposes
API_KEY = "sample-api-key-not-real-0000000000"
DB_PASSWORD = "SuperSecret123!"

import pickle

def load_session(data):
    return pickle.loads(data)  # insecure deserialization

def get_user(username):
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchone()


def backup_database(filename):
    os.system("cp " + filename + " /backups/" + filename)


def run_user_script(code):
    eval(code)


def connect_to_db():
    return sqlite3.connect(f"postgresql://admin:{DB_PASSWORD}@localhost/app")


if __name__ == "__main__":
    print(get_user("alice"))
