import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "data" / "catalogue.db"
SCHEMA = """
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    topic TEXT NOT NULL
)
"""


def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(DB_PATH, autocommit=False)) as con:
        with con:
            con.execute(SCHEMA)


def list_items(topic=None):
    with closing(sqlite3.connect(DB_PATH, autocommit=False)) as con:
        if topic is None:
            rows = con.execute(
                "SELECT id, title, topic FROM items ORDER BY id"
            ).fetchall()
        else:
            rows = con.execute(
                "SELECT id, title, topic FROM items WHERE topic = ? ORDER BY id",
                (topic,),
            ).fetchall()

    return [
        {"id": item_id, "title": title, "topic": item_topic}
        for item_id, title, item_topic in rows
    ]


def add_item(title, topic):
    with closing(sqlite3.connect(DB_PATH)) as con:
        with con:
            cursor = con.execute(
                "INSERT INTO items (title, topic) VALUES (?, ?)",
                (title, topic),
            )
            item_id = cursor.lastrowid

    return {"id": item_id, "title": title, "topic": topic}


def update_item(item_id, title, topic):
    with closing(sqlite3.connect(DB_PATH, autocommit=False)) as con:
        with con:
            cursor = con.execute(
                "UPDATE items SET title = ?, topic = ? WHERE id = ?",
                (title, topic, item_id),
            )
            updated = cursor.rowcount

    return updated > 0