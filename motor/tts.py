"""Genera la narración de cada escena con ElevenLabs (voz Liam).
Uso: ELEVENLABS_API_KEY=... python3 motor/tts.py RUTA_SCRIPT_VIDEO.py CARPETA_SALIDA
El script del vídeo debe definir la lista NARR (un texto por escena)."""
import json, os, subprocess, sys, importlib.util

VOICE_ID = "TX3LPaxmHKxFdv7VOQHJ"  # Liam (voz de serie, permitida en el plan gratis)
script, outdir = sys.argv[1], sys.argv[2]
key = os.environ["ELEVENLABS_API_KEY"]
spec = importlib.util.spec_from_file_location("v", script)
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
N = mod.NARR
os.makedirs(outdir, exist_ok=True)
for i, t in enumerate(N):
    body = {"text": t, "model_id": "eleven_multilingual_v2", "language_code": "es",
            "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True}}
    if i: body["previous_text"] = N[i - 1]
    if i + 1 < len(N): body["next_text"] = N[i + 1]
    mp3 = f"{outdir}/n{i}.mp3"
    code = subprocess.run(["curl", "-s", "-o", mp3, "-w", "%{http_code}", "-X", "POST",
                           "-H", f"xi-api-key: {key}", "-H", "Content-Type: application/json",
                           f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}?output_format=mp3_44100_128",
                           "-d", json.dumps(body)], capture_output=True, text=True).stdout
    if code != "200":
        sys.exit(f"ElevenLabs error {code} en escena {i}: {open(mp3).read()[:300]}")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-ac", "1", "-ar", "44100", f"{outdir}/n{i}.wav"], check=True)
    print("escena", i, "ok")
