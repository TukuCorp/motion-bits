import os, subprocess, json, urllib.request
OUT=r"C:/Users/tukum/Downloads/motion-bits/_mb/sb-audio/voice"
# extra kept: byssanlull CC-BY 4.0
extra=("voice_byssanlull-hummed_drotzruhn_freesound-405202.mp3","https://cdn.freesound.org/previews/405/405202_6616150-hq.mp3")
dest=os.path.join(OUT,extra[0])
if not os.path.exists(dest):
    req=urllib.request.Request(extra[1], headers={"User-Agent":"Mozilla/5.0 sb-voice-research"})
    with urllib.request.urlopen(req, timeout=60) as r: data=r.read()
    open(dest,"wb").write(data)
    print("extra",extra[0],len(data),flush=True)

meta=[
 # file, licence exact, credit, source page
 ("voice_woman-humming_pennywind_freesound-816688.mp3","Creative Commons 0","none required (CC0); courteously: woman humming by Pennywind, Freesound 816688","https://freesound.org/people/Pennywind/sounds/816688/"),
 ("voice_mother-singing_iamgiorgio_freesound-371307.mp3","Creative Commons 0","none required (CC0); courteously: C5_mother singing by Iamgiorgio, Freesound 371307","https://freesound.org/people/Iamgiorgio/sounds/371307/"),
 ("voice_byssanlull-hummed_drotzruhn_freesound-405202.mp3","Attribution 4.0 (CC BY 4.0)","byssanlull.wav by drotzruhn (CC BY 4.0), Freesound 405202","https://freesound.org/people/drotzruhn/sounds/405202/"),
 ("voice_to-war-shout_qubodup_freesound-161967.mp3","Creative Commons 0","none required (CC0); courteously: To War shout by qubodup, Freesound 161967","https://freesound.org/people/qubodup/sounds/161967/"),
 ("voice_high-chant_adharca_freesound-319254.mp3","Creative Commons 0","none required (CC0); courteously: High chant by adharca, Freesound 319254","https://freesound.org/people/adharca/sounds/319254/"),
 ("voice_buddhist-monk-chant_mycompasstv_freesound-383167.mp3","Creative Commons 0","none required (CC0); courteously: Buddhist Monk Chant/prayer, China by mycompasstv, Freesound 383167","https://freesound.org/people/mycompasstv/sounds/383167/"),
 ("voice_vietnamese-theatre-1928_commons_xu-an-bang-qui-phi.ogg","Public domain","Public domain; Traditional Vietnamese cai luong, Phuoc Cuong troupe, c.1928 (source: Free Music Archive / Excavated Shellac via Wikimedia Commons)","https://commons.wikimedia.org/wiki/File:X%E1%BB%AD_%C3%A1n_B%C3%A0ng_Qu%C3%AD_Phi_(c._1928).ogg"),
 ("whoosh_reverse-swell_qvantor_freesound-877966.mp3","Creative Commons 0","none required (CC0); courteously: Reverse Swell 2.5s by Qvantor, Freesound 877966","https://freesound.org/people/Qvantor/sounds/877966/"),
 ("coins_pouring_thewoodlandnomad_freesound-363089.mp3","Creative Commons 0","none required (CC0); courteously: Coins Being Poured by TheWoodlandNomad, Freesound 363089","https://freesound.org/people/TheWoodlandNomad/sounds/363089/"),
 ("coins_handing-04_anthousai_freesound-336567.mp3","Creative Commons 0","none required (CC0); courteously: coins 04 by Anthousai, Freesound 336567","https://freesound.org/people/Anthousai/sounds/336567/"),
 ("chain_whip-crack_mycompasstv_freesound-456897.mp3","Creative Commons 0","none required (CC0); courteously: whip crack with chain by mycompasstv, Freesound 456897","https://freesound.org/people/mycompasstv/sounds/456897/"),
 ("plate_shatter_jcsg_freesound-565642.mp3","Creative Commons 0","none required (CC0); courteously: Plate Break 1 by jc.sg, Freesound 565642","https://freesound.org/people/jc.sg/sounds/565642/"),
 ("night_crickets_sengjinn_freesound-175020.mp3","Creative Commons 0","none required (CC0); courteously: AMBIENCE NIGHT FIELD CRICKET 01 by sengjinn, Freesound 175020","https://freesound.org/people/sengjinn/sounds/175020/"),
 ("wind_forest-loop_noxsound_freesound-530908.mp3","Creative Commons 0","none required (CC0); courteously: Ambiance_Wind_Forest_Trees_Loop_01 by Nox_Sound, Freesound 530908","https://freesound.org/people/Nox_Sound/sounds/530908/"),
 ("crowd_mob-voices_fillmat_freesound-384401.mp3","Creative Commons 0","none required (CC0); courteously: Crowd/Mob/Riot Noise by FillMat, Freesound 384401","https://freesound.org/people/FillMat/sounds/384401/"),
 ("crowd_battle-screams_florianreichelt_freesound-563011.mp3","Creative Commons 0","none required (CC0); courteously: People screaming charging into battle by florianreichelt, Freesound 563011","https://freesound.org/people/florianreichelt/sounds/563011/"),
 ("fire_crackling-01_kingsrow_freesound-181563.mp3","Creative Commons 0","none required (CC0); courteously: Fire Crackling 01 by kingsrow, Freesound 181563","https://freesound.org/people/kingsrow/sounds/181563/"),
 ("wing_large-bird-flutter_anebulafont_freesound-651753.mp3","Creative Commons 0","none required (CC0); courteously: Large bird wing flutter by anebulafont, Freesound 651753","https://freesound.org/people/anebulafont/sounds/651753/"),
 ("boom_cinematic_qvantor_freesound-879258.mp3","Creative Commons 0","none required (CC0); courteously: Cinematic Boom by Qvantor, Freesound 879258","https://freesound.org/people/Qvantor/sounds/879258/"),
 ("magic_glittery-glissando_opticaillusions_freesound-521885.mp3","Creative Commons 0","none required (CC0); courteously: Glittery Glissando by opticaillusions, Freesound 521885","https://freesound.org/people/opticaillusions/sounds/521885/"),
]
rows=[]
for fname,lic,credit,src in meta:
    p=os.path.join(OUT,fname)
    if not os.path.exists(p):
        print("MISSING",fname); continue
    size=os.path.getsize(p)
    # ffprobe json
    out=subprocess.run(["ffprobe","-v","quiet","-print_format","json","-show_format","-show_streams",p],capture_output=True,text=True)
    try:
        d=json.loads(out.stdout); fmt=d.get("format",{}); st=(d.get("streams") or [{}])[0]
        dur=float(fmt.get("duration",0)); codec=st.get("codec_name","?"); sr=st.get("sample_rate","?")
    except Exception as e:
        dur=0; codec="ERR"; sr="?"
    print(f"{fname} dur={dur:.3f} codec={codec} sr={sr} bytes={size}")
    rows.append({"file":fname,"licence":lic,"credit":credit,"source":src,"duration":round(dur,3),"codec":codec,"sr":sr,"bytes":size})
# write LICENSES.tsv (file, licence, credit, source URL, date fetched)
with open(os.path.join(OUT,"LICENSES.tsv"),"w",encoding="utf-8") as f:
    f.write("file\tlicence\tcredit\tsource_url\tdate_fetched\tduration_s\tcodec\tsample_rate_hz\tbytes\tkind\n")
    for r in rows:
        kind="original-ogg" if r["file"].endswith(".ogg") else "PREVIEW-hq-mp3 (Freesound preview derivative; original WAV needs Freesound login download)"
        f.write(f'{r["file"]}\t{r["licence"]}\t{r["credit"]}\t{r["source"]}\t2026-12-08\t{r["duration"]}\t{r["codec"]}\t{r["sr"]}\t{r["bytes"]}\t{kind}\n')
with open("_kept.json","w",encoding="utf-8") as f: json.dump(rows,f,indent=1,ensure_ascii=False)
print("TOTAL files",len(rows),"bytes",sum(r['bytes'] for r in rows))
