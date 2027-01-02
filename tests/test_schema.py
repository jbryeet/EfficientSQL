import sqlite3

from src.schema import get_schema


def test_schema_contains_table(tmp_path):
    db = tmp_path / "t.db"
    conn = sqlite3.connect(db)
    conn.execute("CREATE TABLE students (id INT, name TEXT)")
    conn.commit()
    conn.close()

    assert get_schema(db) == "CREATE TABLE students (id INT, name TEXT);"