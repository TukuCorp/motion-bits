import urllib.request, re
def get(url):
    req=urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0 sb-voice-research"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8","replace")
for pack in [46647,46705]:
    url=f'https://freesound.org/search/?f=pack_grouping%3A%22{pack}_x%22&g=1'
    # use proper search url from pack page
    base="https://freesound.org/search/?f=pack_grouping%3A%2246647_Synthesized+Whooshes%2C+Transitions+and+Wind%22&s=Date+added+%28newest+first%29&g=1" if pack==46647 else "https://freesound.org/search/?f=pack_grouping%3A%2246705_Cinematic+Booms%2C+Trailer+Hits+and+Dun+Dun+Dun+Stings%22&s=Date+added+%28newest+first%29&g=1"
    url=base+"&page=2"
    print("PACK",pack, flush=True)
    try:
        txt=get(url)
        print("len",len(txt))
        seen={}
        for m in re.finditer(r'/people/[^/]+/sounds/(\d+)/"[^>]*>([^<]+)', txt):
            seen[m.group(1)]=m.group(2).strip()
        for k,v in seen.items(): print(k,v)
    except Exception as e:
        print("ERR",e)
