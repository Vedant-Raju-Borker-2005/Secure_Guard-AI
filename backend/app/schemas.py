from pydantic import BaseModel
from typing import Optional

class JobCreate(BaseModel):
    s3_key: str

class JobOut(BaseModel):
    id: int
    user_id: int
    s3_key: str
    status: str
    
    video_score: Optional[float] = None
    audio_score: Optional[float] = None
    final_score: Optional[float] = None
    verdict: Optional[str] = None
    
    heatmap_url: Optional[str] = None
    spectrogram_url: Optional[str] = None
    error: Optional[str] = None

    class Config:
        orm_mode = True
