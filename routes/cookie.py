from fastapi import APIRouter, Request, Response
from core.cookie import (
    get_nav_state_from_cookie,
    save_nav_state_to_cookie,
    clear_nav_cookie,
    COOKIE_KEY,
)

router = APIRouter(prefix="/api/cookie", tags=["cookie"])

@router.get("/get")
async def cookie_get(request: Request):
    """쿠키 읽기 테스트 엔드포인트"""
    cookies = dict(request.cookies)
    return {
        "cookie": cookies.get(COOKIE_KEY)
    }
    
@router.get("/delete")
async def cookie_delete(request: Request, response: Response):
    """쿠키 삭제 테스트 엔드포인트"""
    clear_nav_cookie(response)
    return {
        "status": "success",
        "message": "쿠키가 성공적으로 삭제되었습니다."
    }