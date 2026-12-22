import asyncio
import os
import tempfile
import edge_tts
import pygame

pygame.mixer.init()

async def _speak_async(text: str, voice: str = "en-GB-RyanNeural"):
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as f:
        out_path = f.name

    try:
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(out_path)

        pygame.mixer.music.load(out_path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
        pygame.mixer.music.unload()
    finally:
        if os.path.exists(out_path):
            os.remove(out_path)

def speak(text: str, voice: str = "en-GB-RyanNeural"):
    if not text:
        return
    asyncio.run(_speak_async(text, voice))