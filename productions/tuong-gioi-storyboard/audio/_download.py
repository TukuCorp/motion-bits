import urllib.request, os, json
OUT=r"C:/Users/tukum/Downloads/motion-bits/_mb/sb-audio/voice"
os.makedirs(OUT, exist_ok=True)
kept=[
 ("voice_woman-humming_pennywind_freesound-816688.mp3","816/816688_11764891"),
 ("voice_mother-singing_iamgiorgio_freesound-371307.mp3","371/371307_5302340"),
 ("voice_to-war-shout_qubodup_freesound-161967.mp3","161/161967_71257"),
 ("voice_high-chant_adharca_freesound-319254.mp3","319/319254_4366671"),
 ("voice_buddhist-monk-chant_mycompasstv_freesound-383167.mp3","383/383167_3902754"),
 ("whoosh_reverse-swell_qvantor_freesound-877966.mp3","877/877966_19512113"),
 ("coins_pouring_thewoodlandnomad_freesound-363089.mp3","363/363089_6612464"),
 ("coins_handing-04_anthousai_freesound-336567.mp3","336/336567_5923045"),
 ("chain_whip-crack_mycompasstv_freesound-456897.mp3","456/456897_3902754"),
 ("plate_shatter_jcsg_freesound-565642.mp3","565/565642_12718478"),
 ("night_crickets_sengjinn_freesound-175020.mp3","175/175020_2979997"),
 ("wind_forest-loop_noxsound_freesound-530908.mp3","530/530908_9250976"),
 ("crowd_mob-voices_fillmat_freesound-384401.mp3","384/384401_3252134"),
 ("crowd_battle-screams_florianreichelt_freesound-563011.mp3","563/563011_6253486"),
 ("fire_crackling-01_kingsrow_freesound-181563.mp3","181/181563_1857065"),
 ("wing_large-bird-flutter_anebulafont_freesound-651753.mp3","651/651753_10633223"),
 ("boom_cinematic_qvantor_freesound-879258.mp3","879/879258_19512113"),
 ("magic_glittery-glissando_opticaillusions_freesound-521885.mp3","521/521885_7363906"),
]
def dl(url, dest):
    req=urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0 sb-voice-research"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data=r.read()
    with open(dest,"wb") as f: f.write(data)
    return len(data)

results=[]
for fname, base in kept:
    dest=os.path.join(OUT,fname)
    url=f"https://cdn.freesound.org/previews/{base}-hq.mp3"
    try:
        n=dl(url,dest); kind="hq-preview"
    except Exception as e:
        url=f"https://cdn.freesound.org/previews/{base}-lq.mp3"
        n=dl(url,dest); kind="lq-preview (hq failed: "+str(e)[:80]+")"
    print(fname, kind, n, flush=True)
    results.append({"file":fname,"url":url,"kind":kind,"bytes":n})

# Commons authentic VN theatre
cname="voice_vietnamese-theatre-1928_commons_xu-an-bang-qui-phi.ogg"
curl="https://upload.wikimedia.org/wikipedia/commons/6/6c/X%E1%BB%AD_%C3%A1n_B%C3%A0ng_Qu%C3%AD_Phi_%28c._1928%29.ogg"
n=dl(curl, os.path.join(OUT,cname))
print(cname,"commons",n,flush=True)
results.append({"file":cname,"url":curl,"kind":"original","bytes":n})
with open("_downloaded.json","w",encoding="utf-8") as f: json.dump(results,f,indent=1)
print("DONE",len(results))
