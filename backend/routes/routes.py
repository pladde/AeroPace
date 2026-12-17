from fastapi import APIRouter, UploadFile, File
from backend.service.gpx_service import analyze_gpx

router = APIRouter()


@router.post("/analyze_gpx")
def post_analyze_gpx(file: UploadFile = File(...)):
    return analyze_gpx(file.file)