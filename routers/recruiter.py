from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, get_db
from models import User, Job
from schemas import JobCreate, JobOut

router = APIRouter(prefix="/recruiter", tags=["recruiter"])

@router.post("/post_job", response_model=JobOut)
def post_job(job: JobCreate, recruiter_id: int, db: Session = Depends(get_db)):
    recruiter = db.query(User).filter(User.id == recruiter_id, User.role == "recruiter").first()
    if not recruiter:
        raise HTTPException(status_code=403, detail="Unauthorized")
    
    new_job = Job(title=job.title, description=job.description, recruiter_id=recruiter_id)
    db.add(new_job)
    db.commit()
    db.refresh(new_job)
    return new_job

@router.get("/applicants/{job_id}")
def get_applicants(job_id: int, recruiter_id: int, db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id, Job.recruiter_id == recruiter_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found or unauthorized")

    applicants = [{"candidate_id": app.candidate_id} for app in job.applications]
    return {"job_id": job_id, "applicants": applicants}
