import os
import mysql.connector
from flask import Flask, request, redirect
from markupsafe import escape

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
    )

@app.route("/")
def home():
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT text FROM messages ORDER BY id DESC")
    items = "".join(f"<li>{escape(row[0])}</li>" for row in cur.fetchall())
    db.close()
    return f"""<h1>My Guestbook</h1>
    <form method="post" action="/add">
      <input name="text" maxlength="200" required>
      <button>Save</button>
    </form>
    <ul>{items}</ul>"""

@app.route("/add", methods=["POST"])
def add():
    db = get_db()
    cur = db.cursor()
    cur.execute("INSERT INTO messages (text) VALUES (%s)",
                (request.form["text"],))
    db.commit()
    db.close()
    return redirect("/")

@app.route("/health")
def health():
    get_db().close()
    return "OK"