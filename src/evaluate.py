import sqlite3
from collections import Counter
import time

def run_query(db_path, sql, timeout=5.0):
    """Return the rows, or None if the SQL fails or takes too long."""
    conn = sqlite3.connect(db_path)
    deadline = time.monotonic() + timeout
    conn.set_progress_handler(lambda: time.monotonic() > deadline, 1000)
    try:
        return conn.execute(sql).fetchall()
    except (sqlite3.Error, sqlite3.Warning):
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

endless = """
WITH RECURSIVE c(x) AS (SELECT 1 UNION ALL SELECT x + 1 FROM c)
SELECT count(*) FROM c
"""
print(run_query(":memory:", endless, timeout=2))

def score(examples):
    """examples is a list of (db_path, predicted_sql, gold_sql)."""
    correct = 0
    invalid = 0
    for db_path, predicted_sql, gold_sql in examples:
        if run_query(db_path, predicted_sql) is None:
            invalid += 1
        if is_correct(db_path, predicted_sql, gold_sql):
            correct += 1
    total = len(examples)
    return {"accuracy": correct / total, "invalid_rate": invalid / total}