import json

data = {"name": "Ravi", "age": 20}

with open("patient.json", "w") as f:
    json.dump(data, f)

with open("patient.json", "r") as f:
    print(json.load(f))