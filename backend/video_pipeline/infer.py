import random
import time

def video_infer(video_path: str):
    time.sleep(2) # Simulate processing
    score = random.uniform(0.1, 0.95)
    meta = {
        'heatmap_path': 'mock_heatmap.png'
    }
    return score, meta
