from flask import Flask, request
import sqlite3
import subprocess
import pickle

app = Flask(__name__)

SECRET_KEY = "super-secret-password"

@app.route("/user")
def get_user():
    user_id = request.args.get("id")

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # SQL Injection
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)

    return str(cursor.fetchall())

@app.route("/ping")
def ping():
    host = request.args.get("host")

    # Command injection
    result = subprocess.getoutput(f"ping -c 1 {host}")
    return result

@app.route("/deserialize", methods=["POST"])
def deserialize():
    data = request.data

    # Insecure deserialization
    obj = pickle.loads(data)
    return str(obj)

@app.route("/xss")
def xss():
    name = request.args.get("name")
    return f"<h1>Hello {name}</h1>"  # XSS

if __name__ == "__main__":
    app.run(debug=True)
