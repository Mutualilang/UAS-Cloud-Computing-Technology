import json

with open("m0.ndjson", encoding="utf-8") as f:
    for i, line in enumerate(f):
        data = json.loads(line)
        # print only short fields so the output stays readable
        print({k: (str(v)[:80]) for k, v in data.items()})
        if i == 2:
            break