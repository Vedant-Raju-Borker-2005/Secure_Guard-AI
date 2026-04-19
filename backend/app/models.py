from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from app.db import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, default=1) # Mock User ID
    s3_key = Column(String, index=True)
    status = Column(String, default="PENDING")
    
    video_score = Column(Float, nullable=True)
    audio_score = Column(Float, nullable=True)
    final_score = Column(Float, nullable=True)
    verdict = Column(String, nullable=True)
    
    heatmap_url = Column(String, nullable=True)
    spectrogram_url = Column(String, nullable=True)
    
    error = Column(String, nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
