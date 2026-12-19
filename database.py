
import sqlite3

DB_NAME = "tickets.db"


def connect():
    return sqlite3.connect(DB_NAME)


def init_db():
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS routes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                origin TEXT NOT NULL,
                destination TEXT NOT NULL,
                origin_code TEXT NOT NULL,
                destination_code TEXT NOT NULL,
                UNIQUE(origin_code, destination_code)
            )
        """)

        db.execute("""
            INSERT OR IGNORE INTO routes
            (origin, destination, origin_code, destination_code)
            VALUES
            ('Ташкент', 'Нукус', '2900000', '2900970'),
            ('Нукус', 'Ташкент', '2900970', '2900000')
        """)


def get_routes():
    with connect() as db:
        rows = db.execute("""
            SELECT id, origin, destination,
                   origin_code, destination_code
            FROM routes
        """).fetchall()

    return rows


def add_route(origin, destination, origin_code, destination_code):
    with connect() as db:
        db.execute("""
            INSERT OR IGNORE INTO routes
            (origin, destination, origin_code, destination_code)
            VALUES (?, ?, ?, ?)
        """, (origin, destination, origin_code, destination_code))


def remove_route(route_id):
    with connect() as db:
        db.execute(
            "DELETE FROM routes WHERE id = ?",
            (route_id,)
        )
