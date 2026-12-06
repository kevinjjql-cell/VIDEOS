"""Une la narración por escenas (n0.wav..n5.wav) y calcula duraciones y movimiento de boca.
Uso: python3 build_audio.py CARPETA_WAVS SALIDA_WAV SALIDA_JSON"""
import wave, json, sys, glob, numpy as np

LEAD, TAIL, FPS = 0.2, 0.45, 30
src, out_wav, out_json = sys.argv[1:4]
durs, env, segs = [], [], []
sr = None
for i in range(len(glob.glob(f"{src}/n*.wav"))):
    w = wave.open(f"{src}/n{i}.wav"); sr = w.getframerate()
    a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    # recortar silencios de los extremos
    nz = np.where(np.abs(a) > 0.01)[0]
    if len(nz): a = a[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.08 * sr)]
    d = LEAD + len(a) / sr + TAIL
    d = round(round(d * FPS) / FPS, 4); durs.append(d)
    full = np.zeros(int(round(d * sr)), np.float32)
    s0 = int(LEAD * sr); full[s0:s0 + len(a)] = a
    segs.append(full)
    hop = sr / FPS
    rms = np.array([np.sqrt(np.mean(full[int(k * hop):int((k + 1) * hop)] ** 2)) for k in range(int(round(d * FPS)))])
    rms = rms / (np.percentile(rms[rms > 0], 90) + 1e-6)
    lev = np.clip(rms, 0, 1); lev = np.where(lev < 0.15, 0, lev)
    env.append([round(float(x), 3) for x in lev])
audio = np.concatenate(segs)
audio = audio / max(1e-6, np.abs(audio).max()) * 0.89
with wave.open(out_wav, "wb") as o:
    o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr)
    o.writeframes((audio * 32767).astype(np.int16).tobytes())
json.dump({"dur": durs, "env": env}, open(out_json, "w"))
print(durs, round(sum(durs), 2))
