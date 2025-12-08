from fastapi import FastAPI, Request, Response
from datetime import datetime
from routes.navigation import router as navigation_router
from routes.cookie import router as cookie_router
import uuid

app = FastAPI()

# 라우터 등록
app.include_router(navigation_router)
app.include_router(cookie_router)

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "caanip-backend"
    }
