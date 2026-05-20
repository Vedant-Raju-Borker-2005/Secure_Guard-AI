import time
from transformers import pipeline
import torch
import librosa

# Load the model outside the function so it's only loaded once
_audio_model = None

def get_audio_model():
    global _audio_model
    if _audio_model is None:
        device = 0 if torch.cuda.is_available() else -1
        # Use a model fine-tuned for deepfake audio detection
        _audio_model = pipeline("audio-classification", model="MelodyMachine/Deepfake-audio-detection-V2", device=device)
    return _audio_model

def audio_infer(audio_path: str):
    model = get_audio_model()

    try:
        # Load audio using librosa (transformers pipelines can also accept raw audio data directly)
        # We read the first 10 seconds to avoid processing huge files, resampled to 16kHz
        waveform, sample_rate = librosa.load(audio_path, sr=16000, duration=10.0)
    except Exception as e:
        return 0.5, {'error': f'Failed to load audio: {e}'}

    # Pipeline can accept numpy arrays if we pass it directly
    results = model({"raw": waveform, "sampling_rate": sample_rate})

    # The model might return labels like "fake", "real", "spoof", "bonafide"
    # MelodyMachine returns 'spoof' (fake) and 'bonafide' (real) typically
    fake_prob = 0.5
    for res in results:
        label = res['label'].lower()
        if 'spoof' in label or 'fake' in label:
            fake_prob = res['score']
            break
        elif 'bonafide' in label or 'real' in label:
            fake_prob = 1.0 - res['score']
            break

    meta = {
        'spectrogram_path': 'mock_spectrogram.png',
        'duration_analyzed': len(waveform) / sample_rate
    }
    return fake_prob, meta
