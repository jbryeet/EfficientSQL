import sqlite3


def get_schema(db_path):
    """Return the CREATE TABLE statements of a database as one string."""
    conn = sqlite3.connect(db_path)
    rows = conn.execute(
        "SELECT sql FROM sqlite_master "
        "WHERE type = 'table' AND name NOT LIKE 'sqlite_%'"
    ).fetchall()
    conn.close()
    return "\n".join(row[0].strip() + ";" for row in rows)