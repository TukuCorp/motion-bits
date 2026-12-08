import json, urllib.request, urllib.parse, sys
def get(url):
    req=urllib.request.Request(url, headers={"User-Agent":"sb-voice-research/1.0 (educational)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")

def openverse(q, n=8):
    url="https://api.openverse.org/v1/audio/?"+urllib.parse.urlencode({"q":q,"page_size":n,"license_type":"all","fields":"id,title,creator,license,license_version,url,foreign_landing_url,duration,filesize,filetype,category,tags"})
    try:
        d=json.loads(get(url))
        print(f"\n== OPENVERSE {q} count={d.get('result_count')}")
        for x in d.get("results",[])[:n]:
            print(x.get("license"), x.get("license_version"), "|", x.get("title"), "| dur", x.get("duration"), x.get("filetype"), x.get("filesize"), "| creator:", x.get("creator"))
            print("  landing:", x.get("foreign_landing_url"))
            print("  file:", x.get("url"))
            if x.get("tags"): print("  tags:", [t.get("name") for t in x["tags"][:6]])
    except Exception as e:
        print("OV err", q, e)

def commons(q, n=8):
    params={"action":"query","format":"json","generator":"search","gsrsearch":f'filetype:audio {q}',"gsrnamespace":6,"gsrlimit":n,"prop":"imageinfo","iiprop":"url|size|mime|extmetadata","iiurlwidth":0}
    url="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(params)
    try:
        d=json.loads(get(url))
        pages=(d.get("query") or {}).get("pages") or {}
        print(f"\n== COMMONS {q} {len(pages)}")
        for p in pages.values():
            ii=(p.get("imageinfo") or [{}])[0]
            em=ii.get("extmetadata") or {}
            lic=(em.get("LicenseShortName") or {}).get("value","?")
            artist=(em.get("Artist") or {}).get("value","")
            # strip html crudely
            import re
            artist=re.sub("<[^>]+>"," ",artist)[:120]
            print(lic, "|", p.get("title"), "|", ii.get("mime"), ii.get("size"), "| artist:", artist.strip())
            print("  page: https://commons.wikimedia.org/wiki/"+urllib.parse.quote(p.get("title","").replace(" ","_")))
            print("  file:", ii.get("url"))
    except Exception as e:
        print("Commons err", q, e)

def archive(q, n=8):
    params={"q":q+" AND mediatype:audio","fl[]":["identifier","title","creator","licenseurl","downloads"],"rows":n,"output":"json"}
    # build manually
    url="https://archive.org/advancedsearch.php?"+urllib.parse.urlencode({"q":q+" AND mediatype:audio","fl":"identifier,title,creator,licenseurl","rows":n,"output":"json"})
    try:
        d=json.loads(get(url))
        docs=d.get("response",{}).get("docs",[])
        print(f"\n== ARCHIVE {q} numFound={d.get('response',{}).get('numFound')}")
        for x in docs:
            print(x.get("licenseurl","?"), "|", x.get("title"), "|", x.get("identifier"), "| creator:", x.get("creator"))
            print("  page: https://archive.org/details/"+x.get("identifier",""))
    except Exception as e:
        print("Archive err", q, e)

queries_ov = ["vietnamese lullaby", "hat ru vietnam", "choir chant", "male chant shout", "coins pouring", "chain whip crack", "plate shatter ceramic", "fire crackle", "phoenix wing flap", "cinematic boom impact", "magic shimmer sparkle", "wind whoosh riser", "crowd shouting", "incense night ambience"]
for q in queries_ov:
    openverse(q, 6)

for q in ["Vietnamese lullaby", "hat ru", "quan ho singing", "cheo theatre", "Vietnamese chant", "night ambience crickets Vietnam"]:
    commons(q, 6)
    archive(q, 5)
