# caanip-backend

## 개요
이 프로젝트는 실내 네비게이션을 위한 백엔드 API를 제공합니다. 사용자의 자연어 요청과 현장 이미지를 받아 네비게이션 안내를 생성합니다.

## 설치 및 실행

### 사전 요구사항

- Python 3.12 이상
- uv

### 설치

```bash
uv sync
```

### 실행

```bash
uvicorn server:app --reload
```

서버는 기본적으로 `http://localhost:8000`에서 실행됩니다.

API 문서는 `http://localhost:8000/docs`에서 확인할 수 있습니다.

## API 엔드포인트
### POST `/api/navigation/step`

네비게이션 단계별 안내를 요청

**요청:**
- `request_text` (Form): 자연어 요청 텍스트
- `image` (File): 현장 이미지 파일

**응답 예시:**
```json
{
  "schema_version": 1,
  "current_node": 4106,
  "next_node": 4103,
  "move_instruction": {
    "direction_type": "STRAIGHT",
    "angle_deg": 0.0,
    "text_ko": "직진하세요."
  },
  "route_summary": {
    "current_step": 1,
    "total_steps": 3,
    "remaining_steps_text": "엘리베이터 → 4층 410호 → 7층 7201호 순으로 이동",
    "via_nodes": [4150, 410, 7201]
  }
}
```

## 프로젝트 구조

```
caanip-backend/
├── server.py              # FastAPI 애플리케이션 메인 파일
├── mock_responses.py      # 모의 네비게이션 응답 생성 모듈
├── pyproject.toml         # 프로젝트 설정 및 의존성
└── README.md             # 프로젝트 문서
```
