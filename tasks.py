import json

def load_task(level):
    with open(f"data/{level}.json") as f:
        return json.load(f)