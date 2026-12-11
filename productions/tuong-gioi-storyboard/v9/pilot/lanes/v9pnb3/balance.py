import sys, json
sys.path.insert(0, r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v9/pilot/lanes/v9pnb3")
import run_nb3
tab = sys.argv[1]
label = sys.argv[2] if len(sys.argv)>2 else "balance"
# wait a bit for page load via snapshot? driver balance clicks avatar
res = run_nb3.step(tab, "balance", 120000)
print("BALANCE_RESULT", json.dumps(res)[:3000])
print("BALANCE_VALUE", run_nb3.dig(res,"balance"))
with open(r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v9/pilot/lanes/v9pnb3/balance_log.jsonl","a",encoding="utf-8") as f:
    f.write(json.dumps({"label":label,"balance":run_nb3.dig(res,"balance"),"snippet":run_nb3.dig(res,"snippet"),"url":run_nb3.dig(res,"url")})+"\n")
