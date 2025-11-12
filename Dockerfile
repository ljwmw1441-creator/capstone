# 파이썬 공식 이미지를 기반으로 사용
FROM python:3.9-slim

# 컨테이너 내부의 작업 디렉토리를 설정
WORKDIR /usr/src/app

# requirements.txt 파일을 컨테이너로 복사하고 필요한 라이브러리들을 설치
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# 현재 로컬 디렉토리의 모든 파일(app.py, templates 폴더 등)을 컨테이너 내부로 복사
COPY . .

# Flask 애플리케이션을 실행하는 명령어 정의
CMD ["python", "app.py"]