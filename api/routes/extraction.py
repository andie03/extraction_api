from fastapi import APIRouter, UploadFile

from pipeline.pipeline import pipeline

router = APIRouter()


@router.post('/extract')
def extract_pdf(file: UploadFile):
    result = pipeline()

    return result