from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db import Base, engine
from app.api import upload, jobs, results
from app.auth import routes as auth_routes

# Create tables for mockup
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AuthentiMedia API", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # For dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(auth_routes.router, prefix="/auth", tags=["auth"])
app.include_router(upload.router, prefix="/upload", tags=["upload"])
app.include_router(jobs.router, prefix="/jobs", tags=["jobs"])
app.include_router(results.router, prefix="/results", tags=["results"])

@app.get("/health")
def health():
    return {"status": "ok"}
