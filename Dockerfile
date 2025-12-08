# Hugging Face Spaces용 Dockerfile
FROM python:3.12-slim

# uv 설치
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# 작업 디렉토리 설정
WORKDIR /app

# 시스템 의존성 설치 (OpenCV 등에 필요)
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    git \
    && rm -rf /var/lib/apt/lists/*

# 프로젝트 파일 복사
COPY pyproject.toml uv.lock ./

# 의존성 설치 (uv sync 사용)
RUN uv sync --frozen --no-dev

# 소스 코드 복사
COPY . .

# Hugging Face Spaces는 포트 7860 사용
EXPOSE 7860

# uvicorn으로 서버 실행
CMD ["uv", "run", "uvicorn", "server:app", "--host", "0.0.0.0", "--port", "7860"]

