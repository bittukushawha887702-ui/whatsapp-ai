import os
echo flask > requirements.txt
from flask import Flask, request
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("todo.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY,
        task TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        task = request.form.get("task", "")

        if task:
            conn = sqlite3.connect("todo.db")
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO tasks (task) VALUES (?)",
                (task,)
            )
            conn.commit()
            conn.close()

    conn = sqlite3.connect("todo.db")
    cur = conn.cursor()
    rows = cur.execute("SELECT * FROM tasks").fetchall()
    conn.close()

    items = ""
    for row in rows:
        items += f"<li>{row[1]}</li>"

    return f"""
    <h1>SQLite To-Do App</h1>

    <form method="post">
        <input name="task" placeholder="New Task">
        <button type="submit">Add</button>
    </form>

    <ul>
        {items}
    </ul>
    """
import os

app.run(
    host="0.0.0.0",
    port=int(os.environ.get("PORT", 5000))
)

