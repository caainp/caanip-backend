from fastapi import FastAPI, UploadFile, File, Form
from datetime import datetime
from mock_responses import generate_mock_navigation_response

app = FastAPI()

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "caanip-backend"
    }   

@app.post("/api/navigation/step")
async def navigation_step(
    request_text: str = Form(..., description="자연어 요청"),
    image: UploadFile = File(..., description="이미지"),
):
    await image.read()
    response = generate_mock_navigation_response()
    return response