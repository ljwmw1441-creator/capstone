from flask import Flask, render_template, jsonify, redirect, url_for

app = Flask(__name__)

# 3. JSON(JavaScript Object Notation) 형태로 데이터 관리
PROJECT_DATA = {
    "project_title": "웹소설 플랫폼 (EC2 + Docker)",
    "subject": {
        "page_title": "작품주제",
        "title": "웹소설 플랫폼",
        "summary": "기존의 글읽기에서 변화된 플랫폼"
    },
    "rationale": {
        "page_title": "실용적 근거",
        "problem": "소설의 유입에 난이도가 높음.",
        "evidence": "웹툰과 웹소설을 포함한 콘텐츠 관련 연평균 매출액은 약 164억 5400만 원이었고, 이 중 웹소설이 차지하는 비중은 45.3%, 연평균 매출액은 약 74억 5400만 원으로 웹툰 시장에 비해 규모가 작음",
        "expected_value": "소설 유입이 어려운 사람 상대로 추가적인 유입"
    },
    "features": {
        "page_title": "핵심기능",
        "list": ["tts 기능 삽입", "뷰어ui 최적화", "쉬운 접근성"]
    },
    "environment": {
        "page_title": "구현환경",
        "frontend": "HTML, CSS",
        "backend": "Flask, 파이썬 웹 프레임워크",
        "runtime": "Docker, 컨테이너",
        "deploy": "EC2"
    },
    "team": {
        "page_title": "팀 구성 및 역할",
        "members": [
            {"name": "배준혁", "role": "백엔드(API)"},
            {"name": "김대헌", "role": "프론트엔드(UI)"},
            {"name": "이승재", "role": "배포/운영(Docker, AWS)"}
        ]
    }
}

# 모든 페이지 경로 정의
PAGE_ROUTES = {
    "main": {"path": "/"},
    "subject": {"path": "/subject"},
    "rationale": {"path": "/rationale"},
    "features": {"path": "/features"},
    "environment": {"path": "/environment"},
    "team": {"path": "/team"}
}

# 루트 경로 (index)는 main 페이지로 리다이렉트
@app.route('/')
def root():
    return redirect(url_for('main_page'))

# 메인 페이지 라우팅
@app.route('/main')
def main_page():
    return render_template('index.html', 
                           title=PROJECT_DATA["project_title"],
                           routes=PAGE_ROUTES,
                           team_members=PROJECT_DATA['team']['members'])

# 일반 페이지 라우팅 (subject, rationale, features, environment, team)
@app.route('/<page_name>')
def detail_page(page_name):
    if page_name in PROJECT_DATA:
        data = PROJECT_DATA[page_name]
        return render_template('detail.html', 
                               title=PROJECT_DATA["project_title"],
                               routes=PAGE_ROUTES,
                               page_data=data,
                               page_name=page_name)
    return "페이지를 찾을 수 없습니다.", 404

# 4. JSON으로 저장된 데이터가 API로도 제공할 수 있도록 구성
@app.route('/api/<page_name>')
def api_endpoint(page_name):
    if page_name in PROJECT_DATA:
        # PROJECT_DATA[page_name]의 내용을 JSON 응답으로 반환
        return jsonify(PROJECT_DATA[page_name])
    return jsonify({"error": "API 엔드포인트를 찾을 수 없습니다."}), 404


if __name__ == '__main__':
    # 6. 로컬에서 실행 확인 및 배포 가능하도록 설정
    # EC2 배포 시에도 0.0.0.0으로 설정해야 외부 접근이 가능합니다.
    app.run(host='0.0.0.0', port=5000, debug=True)