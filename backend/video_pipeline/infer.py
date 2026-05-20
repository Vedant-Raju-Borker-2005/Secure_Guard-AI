import time
import av
from transformers import pipeline
import torch

# Load the model outside the function so it's only loaded once
_video_model = None

def get_video_model():
    global _video_model
    if _video_model is None:
        device = 0 if torch.cuda.is_available() else -1
        _video_model = pipeline("image-classification", model="prithivMLmods/Deep-Fake-Detector-v2-Model", device=device)
    return _video_model

def video_infer(video_path: str):
    model = get_video_model()
    container = av.open(video_path)

    scores = []
    # Sample every Nth frame to save time
    sample_rate = 10

    for i, frame in enumerate(container.decode(video=0)):
        if i % sample_rate == 0:
            img = frame.to_image()
            results = model(img)
            # The model might return labels like "fake" or "real"
            # We want the probability of it being "fake"
            fake_prob = 0.0
            for res in results:
                if res['label'].lower() == 'fake':
                    fake_prob = res['score']
                    break
                elif res['label'].lower() == 'real':
                    fake_prob = 1.0 - res['score']
                    break
            scores.append(fake_prob)

    if not scores:
        return 0.5, {'error': 'No frames decoded'}

    avg_score = sum(scores) / len(scores)

    meta = {
        'heatmap_path': 'mock_heatmap.png',
        'frames_analyzed': len(scores)
    }
    return avg_score, meta
