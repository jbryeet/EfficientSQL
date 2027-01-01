from src.evaluate import is_correct, run_query, score


def test_same_result_is_correct():
    assert is_correct(":memory:", "SELECT 2 + 1", "SELECT 3")


def test_different_result_is_wrong():
    assert not is_correct(":memory:", "SELECT 4", "SELECT 3")


def test_broken_sql_is_wrong():
    assert not is_correct(":memory:", "SELEC 3", "SELECT 3")


def test_endless_query_is_stopped():
    endless = """
    WITH RECURSIVE c(x) AS (SELECT 1 UNION ALL SELECT x + 1 FROM c)
    SELECT count(*) FROM c
    """
    assert run_query(":memory:", endless, timeout=1) is None

def test_score_counts_correct_and_invalid():
    examples = [
        (":memory:", "SELECT 3", "SELECT 3"),
        (":memory:", "SELECT 4", "SELECT 3"),
        (":memory:", "SELEC 3", "SELECT 3"),
        (":memory:", "SELECT 2 + 1", "SELECT 3"),
    ]
    assert score (examples) == {"accuracy": 0.5, "invalid_rate": 0.25}