import json

with open("knowledge/kb.json") as f:
    KB = json.load(f)

def retrieve(query):
    return KB
