import urllib.request, urllib.parse, re, json
def get(url):
    req=urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0 sb-voice-research"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8","replace")

cands=[
 ("lullaby-sub1","Pennywind",816688),("lullaby-sub2","Iamgiorgio",371307),
 ("chant-shout","qubodup",161967),("chant-whoo","qubodup",161340),
 ("chant-pad","adharca",319254),("chant-monk","mycompasstv",383167),
 ("chain","mycompasstv",456897),("whoosh-riser","Qvantor",877966),
 ("coins-pour","TheWoodlandNomad",363089),("coins-rattle","Anthousai",336567),
 ("plate","jc.sg",565642),("night-room","sengjinn",175020),
 ("wind-mist","Nox_Sound",530908),("crowd-mob","FillMat",384401),
 ("crowd-battle","florianreichelt",563011),("fire","kingsrow",181563),
 ("wing","anebulafont",651753),("boom","Qvantor",879258),
 ("shimmer","opticaillusions",521885),("lullaby-sw-cand","drotzruhn",405202),
 ("thai-NC-reject","heroman",508082),("plate-glass-cand","abstraktgeneriert",233606),
 ("boom-BY-cand","EminYILDIRIM",563018),("riser-cand","Qvantor",877974),
]
out=[]
for key,user,sid in cands:
    url=f"https://freesound.org/people/{user}/sounds/{sid}/"
    try:
        txt=get(url)
        clean=re.sub(r"<[^>]+>"," ",txt); clean=re.sub(r"\s+"," ",clean)
        # licence block: find Creative Commons
        lic=""
        m=re.search(r"(Creative Commons [^ ]+(?: \d\.\d)?|Attribution [^ ]+|CC0|Creative Commons 0)[^U]{0,300}", clean)
        # simpler: snippet around first 'You can copy'
        i=clean.find("You can copy, modify")
        snip=clean[max(0,i-120):i+350] if i>=0 else clean[clean.find("Creative Commons"):clean.find("Creative Commons")+350]
        # preview url
        pm=re.search(r'https://cdn\.freesound\.org/previews/[^"\' ]+\.mp3', txt)
        preview=pm.group(0) if pm else ""
        # duration
        dm=re.search(r"Duration\s+([0-9:.]+)", clean)
        sm=re.search(r"Sample rate\s+([0-9.,]+ [kK]?Hz)", clean)
        typ=re.search(r"Type\s+([A-Za-z]+) \(([^)]+)\)\s+Duration\s+([0-9:.]+)\s+File size\s+([^ ]+ ?[KM]B?)\s+Sample rate\s+([^ ]+(?: [^ ]+)?)", clean)
        desc=""
        # title
        tm=re.search(r"<title>([^<]+)</title>", txt)
        title=re.sub(r".*?Freesound - ","",tm.group(1)) if tm else ""
        rec={"key":key,"user":user,"id":sid,"url":url,"title":title.strip(),"licence_snippet":snip.strip()[:420],"preview":preview,"duration":dm.group(1) if dm else "","sr":sm.group(1) if sm else ""}
        out.append(rec)
        print(f"{key} {sid} | {title.strip()[:70]} | dur={rec['duration']} sr={rec['sr']}")
        print("  LIC:", rec["licence_snippet"][:300])
        print("  PREV:", preview)
    except Exception as e:
        print(key, sid, "ERR", e, flush=True)
        out.append({"key":key,"user":user,"id":sid,"url":url,"error":str(e)})
with open("_verified.json","w",encoding="utf-8") as f: json.dump(out,f,ensure_ascii=False,indent=1)
print("WROTE _verified.json", len(out))

# Commons Xu an file
try:
    params={"action":"query","format":"json","titles":"File:Xử án Bàng Quí Phi (c. 1928).ogg","prop":"imageinfo","iiprop":"url|size|mime|extmetadata"}
    txt=get("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(params))
    d=json.loads(txt); pages=list((d.get("query") or {}).get("pages",{}).values())
    for p in pages:
        ii=(p.get("imageinfo") or [{}])[0]; em=ii.get("extmetadata") or {}
        print("\nCOMMONS XUAN:", p.get("title"), ii.get("mime"), ii.get("size"), ii.get("url"))
        for k in ["LicenseShortName","UsageTerms","Artist","Description"]:
            v=(em.get(k) or {}).get("value",""); print(k, re.sub(r"<[^>]+>"," ",v)[:400])
except Exception as e: print("commons err",e)
