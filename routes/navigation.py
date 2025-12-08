from fastapi import APIRouter, UploadFile, File, Form, Request, Response
from core.navigation import start_navigation, navigation_step as nav_step
from core.cookie import (
    get_nav_state_from_cookie,
    save_nav_state_to_cookie,
    clear_nav_cookie,
)
from mock_responses import generate_mock_navigation_response
import tempfile
import os

router = APIRouter(prefix="/api/navigation", tags=["navigation"])


@router.post("/step")
async def navigation_step_route(
    request: Request,
    response: Response,
    image: UploadFile = File(..., description="이미지"),
):
    # 쿠키에서 plan과 prev_node 읽기
    nav_state = get_nav_state_from_cookie(request)
    
    if not nav_state:
        return {
            "status": "error",
            "message": "네비게이션 세션이 없습니다. /api/navigation/start를 먼저 호출하세요."
        }
    
    plan, prev_node = nav_state
    
    # 이미지를 임시 파일로 저장
    image_content = await image.read()
    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(image.filename)[1]) as tmp_file:
        tmp_file.write(image_content)
        tmp_path = tmp_file.name
    
    try:
        # navigation_step 호출
        plan, nav_output, prev_node = nav_step(
            plan=plan,
            prev_node=prev_node,
            image_path=tmp_path,
        )
        
        # 쿠키에 상태 저장
        save_nav_state_to_cookie(response, plan, prev_node)
        
        return nav_output
    finally:
        # 임시 파일 삭제
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)


@router.post("/start")
async def navigation_start_route(
    response: Response,
    request_text: str = Form(..., description="자연어 요청"),
    start_room: int = Form(..., description="시작 방"),
    image: UploadFile = File(..., description="이미지"),
):
    # 기존 쿠키 초기화 (새 세션 시작)
    clear_nav_cookie(response)
    
    # 이미지를 임시 파일로 저장
    image_content = await image.read()
    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(image.filename)[1]) as tmp_file:
        tmp_file.write(image_content)
        tmp_path = tmp_file.name
    
    try:
        # start_navigation 호출
        plan, nav_output, prev_node = start_navigation(
            user_text=request_text,
            start_room=start_room,
            image_path=tmp_path,
        )
        
        # 쿠키에 상태 저장
        save_nav_state_to_cookie(response, plan, prev_node)
        
        return nav_output
    finally:
        # 임시 파일 삭제
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)


@router.post("/reset")
async def navigation_reset_route(
    response: Response,
):
    clear_nav_cookie(response)
    return {
        "status": "success",
        "message": "네비게이션 세션이 초기화되었습니다."
    }

@router.post("/mock")
async def navigation_mock(
    request_text: str = Form(..., description="자연어 요청"),
    image: UploadFile = File(..., description="이미지"),
):
    await image.read()
    response = generate_mock_navigation_response()
    return response

