import json

from src.evaluate import score

with open("data/spider/dev.json", encoding="utf-8") as f:
    data = json.load(f)

examples = []
for item in data:
    db = item["db_id"]
    path = f"data/spider/database/{db}/{db}.sqlite"
    examples.append((path, item["query"], item["query"]))

print(len(examples), score(examples))