from fastapi import APIRouter
from pydantic import BaseModel
from app.services.analyzer import analyze_text


router = APIRouter()


class AnalyzeRequest(BaseModel):
    text: str


@router.post("/analyze")
def analyze(request: AnalyzeRequest):
    return analyze_text(request.text)