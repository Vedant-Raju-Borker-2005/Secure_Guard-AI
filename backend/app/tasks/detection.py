from app.storage.s3 import download, upload_artifact
from video_pipeline.infer import video_infer
from audio_pipeline.infer import audio_infer
from fusion.fuse import fuse
import tempfile
import os

def run_detection_task(job_id: int):
    from app.db import SessionLocal
    from app.models import Job
    db = SessionLocal()
    job = db.query(Job).get(job_id)
    if not job:
        db.close()
        return

    try:
        job.status = "PROCESSING"
        db.commit()
        
        with tempfile.TemporaryDirectory() as tmp:
            video_path = os.path.join(tmp, "in.mp4")
            audio_path = os.path.join(tmp, "in.wav")
            
            download(job.s3_key, video_path)
            
            # Extract actual audio from video using av
            import av
            try:
                container = av.open(video_path)
                audio_streams = [s for s in container.streams if s.type == 'audio']
                if audio_streams:
                    out_container = av.open(audio_path, 'w', format='wav')
                    out_stream = out_container.add_stream('pcm_s16le', rate=16000)
                    for frame in container.decode(audio_streams[0]):
                        for packet in out_stream.encode(frame):
                            out_container.mux(packet)
                    for packet in out_stream.encode(None):
                        out_container.mux(packet)
                    out_container.close()
                else:
                    # Create an empty dummy file if no audio stream
                    with open(audio_path, 'w') as f:
                        pass
                container.close()
            except Exception as e:
                print(f"Audio extraction failed: {e}")
                # Fallback empty file
                with open(audio_path, 'w') as f:
                    pass

            v_score, v_meta = video_infer(video_path)
            a_score, a_meta = audio_infer(audio_path)
            final, verdict = fuse(v_score, a_score)

            heatmap_url = upload_artifact(v_meta.get('heatmap_path'), job_id)
            spec_url = upload_artifact(a_meta.get('spectrogram_path'), job_id)

            job.video_score = v_score
            job.audio_score = a_score
            job.final_score = final
            job.verdict = verdict
            job.heatmap_url = heatmap_url
            job.spectrogram_url = spec_url
            job.status = "COMPLETED"
            db.commit()
            
    except Exception as e:
        job.status = "FAILED"
        job.error = str(e)
        db.commit()
    finally:
        db.close()
