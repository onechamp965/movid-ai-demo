# MOVID AI 운동 예시 데모

MOVID AI 팀 프로젝트에서 포트폴리오용으로 만든 운동 예시 웹 데모입니다. 채준혁은 AI 코치와 운동 기록 연동을 담당했습니다. 이 저장소는 팀 앱 전체를 포함하지 않습니다.

[팀 프로젝트](https://github.com/Yubin-saves-the-world/Project) · [포트폴리오](https://chae-junhyeok-public-portfolio.vercel.app/#movid)

## 실행
```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn server:app --host 127.0.0.1 --port 8000
```
http://127.0.0.1:8000 을 엽니다. 목표와 시간에 따른 일반 운동 예시를 확인할 수 있습니다. 사진 분석과 Qwen3 코치 원본 기능은 이 데모에 포함되지 않습니다.

## 캡스톤 피드백
정자세 촬영에도 분석이 부정확할 때의 안내와 재촬영 흐름, 운동 지속을 돕는 동기 요소가 향후 개선 과제입니다. 데모는 개인별 진단이나 처방을 제공하지 않습니다.

## 화면 미리보기

### 운동 예시 결과 화면

![운동 예시 결과 화면](docs/images/movid-routine-demo.webp)

### MOVID 일반 운동 예시 입력 페이지

![MOVID 일반 운동 예시 입력 페이지](docs/images/movid-page.png)
