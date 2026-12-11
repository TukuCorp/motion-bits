import json, sys
d = json.load(open(r"productions/tuong-gioi-storyboard/v11/pilot/lanes/v11keys/quota_snapshot.json", encoding="utf-8"))
s = d["snap"]; t = d["text"]
print("tiles:", s.count("Open image in editor"))
print("has_stop:", ('button "Stop"' in s))
print("has_thinking:", "Thinking" in s)
i = t.rfind("Switch to")
print(t[max(0, i - 300): i + 900].replace("\n", " | "))
