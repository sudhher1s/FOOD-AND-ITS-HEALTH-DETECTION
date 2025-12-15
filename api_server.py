import logging
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image
import io
import os

from detection import get_detector, FoodDetectionResult

app = FastAPI(title="FoodKcal API", description="Food detection & calorie estimation (placeholder)", version="0.1.1")
logger = logging.getLogger("foodkcal-api")

@app.get("/")
async def index():
    return FileResponse("web/index.html")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/detect")
async def detect(file: UploadFile = File(...)):
    contents = await file.read()
    image = Image.open(io.BytesIO(contents))
    detector = get_detector()
    result: FoodDetectionResult = detector.detect(image)
    if not result.classes:
        return JSONResponse({"success": False, "message": result.notes}, status_code=200)
    return {
        "success": True,
        "classes": result.classes,
        "estimated_calories": result.calories,
        "notes": result.notes
    }

# Run with: uvicorn api_server:app --host 0.0.0.0 --port 8000
