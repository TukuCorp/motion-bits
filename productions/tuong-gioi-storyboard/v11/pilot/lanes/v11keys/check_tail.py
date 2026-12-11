import json
d = json.load(open(r"productions/tuong-gioi-storyboard/v11/pilot/lanes/v11keys/quota_snapshot.json", encoding="utf-8"))
t = d["text"]
print(t[-2600:])
