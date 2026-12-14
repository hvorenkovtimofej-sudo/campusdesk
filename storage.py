"""SQLite persistence."""
import sqlite3
from contextlib import closing

from domain import next_status, validate


class Repository:
    def __init__(self, path):
        self.path = path
        with closing(self.connect()) as db, db:
            db.execute('CREATE TABLE IF NOT EXISTS requests ('
                       'id INTEGER PRIMARY KEY, room INTEGER NOT NULL, '
                       'description TEXT NOT NULL, category TEXT NOT NULL, '
                       'status TEXT NOT NULL DEFAULT "Новая")')

    def connect(self):
        db = sqlite3.connect(self.path)
        db.row_factory = sqlite3.Row
        return db

    def create(self, room, description, category):
        data = validate(room, description, category)
        with closing(self.connect()) as db, db:
            cursor = db.execute('INSERT INTO requests '
                                '(room, description, category) VALUES (?, ?, ?)', data)
            return cursor.lastrowid

    def list(self, status=''):
        with closing(self.connect()) as db:
            return [dict(row) for row in db.execute(
                'SELECT * FROM requests WHERE (? = "" OR status = ?) ORDER BY id',
                (status, status))]

    def advance(self, request_id):
        with closing(self.connect()) as db, db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT status FROM requests WHERE id = ?',
                             (request_id,)).fetchone()
            if row is None:
                raise ValueError('Заявка не найдена')
            db.execute('UPDATE requests SET status = ? WHERE id = ?',
                       (next_status(row['status']), request_id))
