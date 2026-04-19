import random
import time

def audio_infer(audio_path: str):
    time.sleep(2) # Simulate processing
    score = random.uniform(0.1, 0.95)
    meta = {
        'spectrogram_path': 'mock_spectrogram.png'
    }
    return score, meta
