import sqlite3
from collections import Counter

def run_query(db_path, sql):
    """Return the rows, or None if the SQL fails."""
    conn = sqlite3.connect(db_path)
    try:
        return conn.execute(sql).fetchall()
    except sqlite3.Error:
        return None
    finally:
        conn.close()


def is_correct(db_path, predicted_sql, gold_sql):
    predicted = run_query(db_path, predicted_sql)
    gold = run_query(db_path, gold_sql)
    if predicted is None or gold is None:
        return False
    if "order by" in gold_sql.lower():
        return predicted == gold
    return Counter(predicted) == Counter(gold)


print(is_correct(":memory:", "SELECT 2 + 1", "SELECT 3"))
print(is_correct(":memory:", "SELECT 4", "SELECT 3"))
print(is_correct(":memory:", "SELEC 3", "SELECT 3"))