from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import analyze

app = FastAPI(
    title="AI Bug Detector",
    description="Static analysis tool for React codebases with optional AI suggestions",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Update with frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(analyze.router, prefix="/api", tags=["analyze"])


@app.get("/")
def root():
    return {"message": "AI Bug Detector API is running"}


@app.get("/health")
def health():
    return {"status": "ok"}
