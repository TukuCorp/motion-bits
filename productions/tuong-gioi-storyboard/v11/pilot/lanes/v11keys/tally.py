import json, collections
path = r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard\v11\pilot\lanes\v11keys\run_log.jsonl"
rows = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
print("total entries:", len(rows))
print("outcomes:", dict(collections.Counter(r.get("outcome") for r in rows)))
ok = [r for r in rows if r.get("outcome") == "ok"]
print("ok generations downloaded:", len(ok))
for r in ok:
    print(r.get("name"), "| wait:", str(r.get("wait", {}).get("quotaModel")), "| dl:", str(r.get("download", {}).get("label")))
print("non-ok:")
for r in rows:
    if r.get("outcome") != "ok":
        print(r.get("name"), "|", r.get("outcome"), "| ts", r.get("ts"))
bal = [json.loads(l) for l in open(r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard\v11\pilot\lanes\v11keys\balance_log.jsonl", encoding="utf-8") if l.strip()]
print("balance entries:", [(b.get("label"), b.get("balance")) for b in bal])
