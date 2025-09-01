from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, get_db
from models import User, Job, Application
from schemas import JobOut, ApplyJob, ApplicationOut
from utils import send_email

router = APIRouter(prefix="/candidate", tags=["candidate"])


@router.get("/jobs", response_model=List[JobOut])
def list_jobs(db: Session = Depends(get_db)):
    return db.query(Job).all()

@router.post("/apply", response_model=ApplicationOut)
async def apply_to_job(application: ApplyJob, candidate_id: int, db: Session = Depends(get_db)):
    candidate = db.query(User).filter(User.id == candidate_id, User.role == "candidate").first()
    if not candidate:
        raise HTTPException(status_code=403, detail="Unauthorized")

    job = db.query(Job).filter(Job.id == application.job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    existing = db.query(Application).filter_by(candidate_id=candidate_id, job_id=job.id).first()
    if existing:
        raise HTTPException(status_code=400, detail="Already applied")

    app = Application(candidate_id=candidate_id, job_id=job.id)
    db.add(app)
    db.commit()
    db.refresh(app)
    
    recruiter = db.query(User).filter(User.id == job.recruiter_id).first()
    if recruiter:
        print('MAil SENT')
        await send_email(
            to_email=candidate.email,
            subject="Application Submitted",
            content=f"You have successfully applied to the job: {job.title}."
        )
        """await send_email(
            to_email=recruiter.email,
            subject="New Applicant",
            content=f"{candidate.email} has applied to your job: {job.title}."
        )"""
    #send_email(candidate.email, "Application Submitted", f"You applied to {job.title}")
    #send_email(recruiter.email, "New Applicant", f"{candidate.email} applied to your job: {job.title}")

    return app

@router.get("/applications", response_model=List[ApplicationOut])
def view_applied_jobs(candidate_id: int, db: Session = Depends(get_db)):
    candidate = db.query(User).filter(User.id == candidate_id, User.role == "candidate").first()
    if not candidate:
        raise HTTPException(status_code=403, detail="Unauthorized")

    return db.query(Application).filter_by(candidate_id=candidate_id).all()
