from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pathlib import Path
import uuid, shutil

from app.modules.vision_analyser import VisionAnalyzer
from app.modules.roast_generator import RoastGenerator
from app.modules.safety_filter import SafetyFilter

app = FastAPI(title="RoastBot API", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

vision = VisionAnalyzer()
roaster = RoastGenerator()
safety = SafetyFilter()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_FILE_SIZE = 5 * 1024 * 1024

@app.get("/")
def root():
    return {"status": "RoastBot running"}

@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(400, "Invalid file type")

    ext = Path(file.filename).suffix
    tmp = UPLOAD_DIR / f"{uuid.uuid4()}{ext}"

    with open(tmp, "wb") as f:
        shutil.copyfileobj(file.file, f)

    if tmp.stat().st_size > MAX_FILE_SIZE:
        tmp.unlink()
        raise HTTPException(400, "File too large")

    try:
        features = vision.analyze(str(tmp))
        roast = roaster.generate_roast(features)

        if not safety.is_safe(roast):
            roast = "Even I refused to say that. Try another photo."

        return JSONResponse({
            "success": True,
            "roast": roast,
            "features_detected": features
        })

    finally:
        tmp.unlink()

@app.get("/health")
def health():
    return {
        "vision_ready": vision.is_ready(),
        "ollama_ready": roaster.is_ready()
    }