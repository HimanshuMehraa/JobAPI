from fastapi import FastAPI
from database import Base, engine
from routers import auth, recruiter, candidate


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Job Portal API")

app.include_router(auth.router)
app.include_router(recruiter.router)
app.include_router(candidate.router)
