import json, os
here = os.path.dirname(os.path.abspath(__file__))
k = json.load(open(os.path.join(here, "ab_key.json"), encoding="utf-8"))
print("keys ok:", sorted(k.keys()) == ["ab-1", "ab-2", "seed"])
print("seed int:", isinstance(k["seed"], int))
print("values are the two sources:", sorted([k["ab-1"], k["ab-2"]]) == ["score-v6-22s.wav", "score-v7-pilot.wav"])
# verify dip audibility: RMS around 7.55-8.05 vs neighbors in the pilot mix
import subprocess, numpy as np
def dec(p):
    raw = subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","1","-ar","48000","-"],capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32)
for name in ("score-v7-pilot.wav", "ab-1.wav", "ab-2.wav"):
    a = dec(os.path.join(here, name))
    def rms_db(t0,t1):
        seg = a[int(t0*48000):int(t1*48000)].astype(np.float64)
        return 20*np.log10(max(np.sqrt((seg**2).mean()),1e-9))
    print(name, f"7.0-7.55s={rms_db(7.0,7.55):.1f}dB 7.7-7.9s(dip)={rms_db(7.7,7.9):.1f}dB 8.3-8.8s={rms_db(8.3,8.8):.1f}dB")
