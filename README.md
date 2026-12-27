# MOVID AI 운동 예시 데모

MOVID AI 팀 프로젝트에 참여하며 맡은 AI 코치와 운동 기록 연동 범위를 소개하는 포트폴리오 데모입니다. 팀 앱 전체를 복제하거나 포함하지 않습니다.

[웹 데모](https://chae-junhyeok-public-portfolio.vercel.app/apps/movid/index.html) · [포트폴리오의 담당 범위와 평가 기록](https://chae-junhyeok-public-portfolio.vercel.app/#movid) · [팀 저장소](https://github.com/Yubin-saves-the-world/Project)

## 기여 범위

- Python API와 로컬 Qwen3 코치에서 저장된 사진 분석 결과를 참고할 수 있도록 연결했습니다.
- 날짜별 운동 계획과 세트 기록 조회 흐름을 구현했습니다.
- 기록 조회와 공통 검증 로직을 정리했습니다.
- 팀 프로젝트의 평가 결과, 오답과 한계는 포트폴리오 및 팀 저장소 문서에 구분해 기록했습니다.

## 공개 데모에서 할 수 있는 일

목표, 부위, 주간 횟수와 시간을 골라 규칙 기반의 일반 운동 예시를 만들 수 있습니다. 사진 분석과 Qwen3 코치 기능은 이 공개 데모에 포함되지 않으며 팀 앱 및 로컬 서버에서 다룹니다.

## 실행

~~~sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn server:app --host 127.0.0.1 --port 8000
~~~

브라우저에서 http://127.0.0.1:8000 을 엽니다.

## 향후 과제

캡스톤 최종 발표 피드백에 따라 정자세 촬영에서도 분석이 불확실할 때 알리는 흐름과 재촬영 안내, 꾸준한 운동을 돕는 동기 기능을 개선 과제로 정리했습니다. 데모는 개인별 진단이나 운동 처방을 제공하지 않습니다.

## 화면

![일반 운동 예시 결과 화면](docs/images/movid-routine-demo.webp)

![MOVID 일반 운동 예시 입력 화면](docs/images/movid-page.png)
