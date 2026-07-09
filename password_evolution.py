import sqlite3
import hashlib
from flask import Flask, request

app = Flask(__name__)
db_name = "usuarios.db"

@app.route("/")
def index():
    return "Servidor de autenticación - Examen Transversal DRY7122"

@app.route("/signup/v2", methods=["GET", "POST"])
def signup_v2():
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS USER_HASH
                 (USERNAME TEXT PRIMARY KEY NOT NULL,
                  HASH TEXT NOT NULL);""")
    conn.commit()
    try:
        hash_value = hashlib.sha256(request.form["password"].encode()).hexdigest()
        c.execute("INSERT INTO USER_HASH (USERNAME, HASH) VALUES (?, ?)",
                   (request.form["username"], hash_value))
        conn.commit()
    except sqlite3.IntegrityError:
        return "El usuario ya está registrado."
    finally:
        conn.close()
    return "signup success"

def verify_hash(username, password):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute("SELECT HASH FROM USER_HASH WHERE USERNAME = ?", (username,))
    record = c.fetchone()
    conn.close()
    if not record:
        return False
    return record[0] == hashlib.sha256(password.encode()).hexdigest()

@app.route("/login/v2", methods=["GET", "POST"])
def login_v2():
    if request.method == "POST":
        if verify_hash(request.form["username"], request.form["password"]):
            return "login success"
        return "Invalid username/password"
    return "Invalid Method"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5800, ssl_context="adhoc")
