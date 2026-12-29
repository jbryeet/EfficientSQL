from src.prompt import build_prompt


def test_prompt_ends_where_sql_begins():
    prompt = build_prompt("CREATE TABLE s (id INT);", "Show all ids")
    assert prompt.endswith("### SQL:\n")


def test_extra_whitespace_does_not_change_prompt():
    assert build_prompt(" a ", "b\n") == build_prompt("a", "b")
