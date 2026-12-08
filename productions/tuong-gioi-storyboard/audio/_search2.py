import json, urllib.request, urllib.parse, re
def get(url):
    req=urllib.request.Request(url, headers={"User-Agent":"sb-voice-research/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8","replace"), r.headers.get_content_type()

def ov(q,n=6):
    url="https://api.openverse.org/v1/audio/?"+urllib.parse.urlencode({"q":q,"page_size":n})
    try:
        txt,_=get(url); d=json.loads(txt)
        print(f"\n== OV {q} count={d.get('result_count')}")
        for x in d.get("results",[])[:n]:
            print(x.get("license"),x.get("license_version"),"|",x.get("title"),"|durms",x.get("duration"),x.get("filetype"),"|",x.get("creator"))
            print(" ",x.get("foreign_landing_url")); print(" ",x.get("url"))
    except Exception as e: print("err",q,e)

for q in ["wing flap bird large","bird wings flapping","reverse whoosh","wind riser whoosh","whoosh transition","night ambience crickets","crickets night insects","male choir chant war","war chant","monk chant","elderly woman singing","woman humming lullaby","lullaby singing woman","asian lullaby","thai lullaby","crowd shout angry","battle crowd shouting","coins rattle","chain rattle whip","ceramic break plate","magic sparkle fairy","sub boom"]:
    ov(q,5)

# Wikimedia: list audio files in relevant categories via API categorymembers
def commons_cat(cat, n=30):
    params={"action":"query","format":"json","list":"categorymembers","cmtitle":cat,"cmtype":"file","cmlimit":n,"cmnamespace":6}
    url="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(params)
    try:
        txt,_=get(url); d=json.loads(txt)
        mem=d.get("query",{}).get("categorymembers",[])
        print(f"\n== COMMONS CAT {cat} {len(mem)}")
        for m in mem: print(m.get("title"))
    except Exception as e: print("cat err",cat,e)

for c in ["Category:Audio files of music from Vietnam","Category:Traditional music of Vietnam","Category:Music of Vietnam","Category:Audio files in Vietnamese","Category:Vietnamese folk songs","Category:Quan họ","Category:Ca trù","Category:Chầu văn"]:
    commons_cat(c,40)

# Archive specific queries with licenceurl publicdomain / creativecommons
def arch(q,n=8):
    url="https://archive.org/advancedsearch.php?"+urllib.parse.urlencode({"q":q,"fl":"identifier,title,creator,licenseurl,date","rows":n,"output":"json"})
    try:
        txt,_=get(url); d=json.loads(txt); docs=d.get("response",{}).get("docs",[])
        print(f"\n== ARCH {q} found={d.get('response',{}).get('numFound')}")
        for x in docs: print(x.get("licenseurl","?"),"|",x.get("title"),"|",x.get("identifier"),"|",x.get("creator"))
    except Exception as e: print("arch err",q,e)

for q in ['title:(vietnam) AND mediatype:audio AND (lullaby OR "folk song" OR singing)',
          '"Vietnam" AND mediatype:audio AND licenseurl:*creativecommons*',
          'identifier:78_* AND vietnam',
          'collection:smithsonian AND vietnam',
          '"hat ru" AND mediatype:audio',
          '"ru con" AND mediatype:audio',
          'subject:"Vietnam" AND mediatype:audio AND "public domain"']:
    arch(q,8)

# Test freesound page fetch
for url in ["https://freesound.org/people/TheWoodlandNomad/sounds/363089/","https://freesound.org/people/qubodup/sounds/161967/"]:
    try:
        txt,_=get(url)
        # find licence snippet
        idx=txt.lower().find("creative commons")
        print("\nFREESOUND PAGE",url,"len",len(txt))
        print(re.sub(r"<[^>]+>"," ",txt[max(0,idx-200):idx+400])[:600] if idx>=0 else "no CC found in html head")
        # look for license names pattern
        for m in re.finditer(r"(Attribution|Creative Commons|CC0)[^<]{0,120}", txt):
            print("MATCH:", re.sub(r"\s+"," ",m.group(0))[:180]); break
    except Exception as e: print("fs err",url,e)
