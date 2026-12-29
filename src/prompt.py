"""One prompt format, shared by training, evaluation and serving."""


def build_prompt(schema: str, question: str) -> str:
    """Return the text the model sees. It ends where the SQL should begin."""
    return (
        f"### Schema:\n{schema.strip()}\n"
        f"### Question:\n{question.strip()}\n"
        "### SQL:\n"
    )
