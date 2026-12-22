import os
import tempfile
import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write
from faster_whisper import WhisperModel

model = WhisperModel("base", device="cpu", compute_type="int8")

def listen(duration: int = 5, fs: int = 16000) -> str:
    print(f"Listening ({duration}s)... bolo ab!")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype="int16")
    sd.wait()

    peak = int(np.max(np.abs(audio)))
    print(f"Mic signal level: {peak}")

    if peak < 150:
        print("Warning: Mic se almost koi awaz record nahi hui.")
        return ""

    print("Processing...")
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        wav_path = f.name

    try:
        write(wav_path, fs, audio)
        segments, _ = model.transcribe(wav_path, beam_size=5)
        text = " ".join(seg.text for seg in segments).strip()
        print(f"Heard: {text}")
        return text
    finally:
        if os.path.exists(wav_path):
            os.remove(wav_path)