#!/bin/bash
# Git 의존성의 해시를 제거하여 Vercel 빌드 오류 방지

# requirements.txt가 없으면 생성
if [ ! -f requirements.txt ]; then
    uv pip compile pyproject.toml -o requirements.txt
fi

# Git 의존성 라인에서 해시 제거
sed -i.bak 's/\(@ git+[^#]*\)#.*/\1/' requirements.txt 2>/dev/null || true
rm -f requirements.txt.bak

