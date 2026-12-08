import urllib.request, re, sys
urls=[
 "https://pixabay.com/sound-effects/c5-mother-singing-80947/",
 "https://opengameart.org/content/large-wings-flap",
]
for u in urls:
    print("URL",u, flush=True)
    try:
        req=urllib.request.Request(u, headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36","Accept-Language":"en-US"})
        with urllib.request.urlopen(req, timeout=25) as r:
            txt=r.read().decode("utf-8","replace")
            print("status",r.status,"len",len(txt))
            for pat in [r'https://cdn\.pixabay\.com/audio/[^"\' ]+', r'audio/[^"\' ]+\.mp3', r'wings_flap[^"\' ]*', r'cdn\.pixabay[^"\' ]*']:
                ms=re.findall(pat,txt)
                print(pat, ms[:5])
            # licence snippet
            for kw in ["Pixabay Content License","Summary","Royalty-free","CC0","Creative Commons"]:
                i=txt.find(kw)
                if i>=0: print(kw, re.sub(r"<[^>]+>"," ",txt[max(0,i-100):i+300])[:400])
    except Exception as e:
        print("ERR",e, flush=True)
print("done")
