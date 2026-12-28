"""Voice the lines of a story Reel test (story-tests/lines.json) in Krishna's cloned voice, same model and prompt as voiceover.py.
Writes story-tests/voice/<name>-NN.wav (tempo-adjusted like the daily Reels). Krishna, Dec 28, 2026: story Reels with characters."""
import os, sys, json, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import voiceover as vo
import numpy as np, soundfile as sf, torch
from qwen_tts import Qwen3TTSModel
cfg = json.load(open("story-tests/lines.json")); out = "story-tests/voice"; os.makedirs(out, exist_ok=True)
torch.manual_seed(7)
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.float32)
ref, ref_text = vo.voice_prompt(); prompt = m.create_voice_clone_prompt(ref_audio=ref, ref_text=ref_text)
ONLY = [int(x) for x in os.environ.get("ONLY", "").split(",") if x.strip()]
for i, line in enumerate(cfg["lines"], 1):
    if ONLY and i not in ONLY: continue
    wavs, sr = m.generate_voice_clone(text=line, language="English", voice_clone_prompt=prompt)
    a = f"/tmp/l{i}.wav"; sf.write(a, np.asarray(wavs[0], dtype=np.float32).squeeze(), sr)
    dst = f"{out}/{cfg['name']}-{i:02d}.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", a, "-af",
                    f"silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.3:stop_threshold=-45dB,atempo={vo.TEMPO},loudnorm=I=-15:TP=-1.5",
                    "-ar", "48000", "-ac", "1", dst], check=True)
    print(i, line)
