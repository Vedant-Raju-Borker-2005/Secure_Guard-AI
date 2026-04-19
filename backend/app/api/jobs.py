from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from app.schemas import JobCreate, JobOut
from app.models import Job
from app.db import get_db
from app.auth.jwt import get_current_user
from app.tasks.detection import run_detection_task

router = APIRouter()

@router.post("", response_model=JobOut)
def create_job(payload: JobCreate, background_tasks: BackgroundTasks, db: Session = Depends(get_db), user=Depends(get_current_user)):
    job = Job(user_id=user.id, s3_key=payload.s3_key, status="PENDING")
    db.add(job)
    db.commit()
    db.refresh(job)
    
    # Enqueue task locally
    background_tasks.add_task(run_detection_task, job.id)
    return job

@router.get("/{job_id}", response_model=JobOut)
def get_job(job_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    job = db.query(Job).filter_by(id=job_id, user_id=user.id).first()
    if not job:
        raise HTTPException(404, detail="Job not found")
    return job
