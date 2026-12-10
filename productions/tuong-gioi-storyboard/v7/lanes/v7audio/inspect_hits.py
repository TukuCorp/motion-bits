import subprocess, numpy as np
SR=48000
BASE="C:/Users/tukum/Downloads/motion-bits/_mb/sb-audio/"
hits=[
 ("bell","inst/chuong-chua_bell_trp-574663.mp3"),
 ("danbau","inst/dan-bau_phrase_molinsky-497060.mp3"),
 ("plate","voice/plate_shatter_jcsg_freesound-565642.mp3"),
 ("trongdong","inst/substitute-trong-dong_drum-hit_robertmcdonald-139507.mp3"),
 ("sao","inst/sao-truc_flute-night_kevp888-578505.mp3"),
 ("gong","inst/cong-chieng_gong-pagoda_kevp888-578506.mp3"),
 ("trongcai","inst/trong-cai_asian-drums_kevp888-578508.mp3"),
 ("chain","voice/chain_whip-crack_mycompasstv_freesound-456897.mp3"),
 ("boom","voice/boom_cinematic_qvantor_freesound-879258.mp3"),
]
def decode(p):
    raw=subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","2","-ar",str(SR),"-"],capture_output=True).stdout
    return np.frombuffer(raw,dtype=np.float32).reshape(-1,2)
for name,rel in hits:
    a=decode(BASE+rel)
    mono=np.abs(a).max(axis=1)
    win=int(0.05*SR); n=len(mono)//win
    e=mono[:n*win].reshape(n,win).max(axis=1)
    peak=e.max(); idx=int(np.argmax(e>0.08*peak))
    rms=np.sqrt((a.astype(np.float64)**2).mean())
    print(f"{name:10s} dur={len(a)/SR:6.2f}s peak={peak:.3f} rms={rms:.4f} onset~{idx*0.05:.2f}s peakAt={np.argmax(e)*0.05:.2f}s")
# bed window 0.5s RMS
bed=decode("C:/Users/tukum/Downloads/motion-bits/_mb/v6audio/Yearning - Nat Keefe.mp3")
for st in (142.0,143.0,144.0):
    seg=bed[int(st*SR):int((st+22)*SR)]
    print(f"Yearning @{st}: 0.5s RMS dB:", " ".join(f"{20*np.log10(max(np.sqrt((seg[i*SR//2:(i+1)*SR//2].astype(np.float64)**2).mean()),1e-9)):.1f}" for i in range(44)))
