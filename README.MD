# ClassSeat

수업 상황별 강의실 자리 추천 웹 애플리케이션입니다.

## 프로젝트 소개

ClassSeat는 수업 유형, 졸림 정도, 집중 필요도, 교수님 시선 부담, 친구 동반 여부를 입력하면 오늘 앉기 좋은 강의실 자리를 추천하는 서비스입니다.

## 기술 스택

- Frontend: Streamlit
- Backend: FastAPI
- Container: Docker, Docker Compose
- Deployment: AWS EC2

## 서비스 흐름

사용자 입력 → Streamlit → FastAPI POST 요청 → 추천 결과 JSON 반환 → Streamlit 결과 출력

## 실행 방법

```bash
docker compose up --build -d

기본 실행 방법은 Docker Compose를 사용한다.
단, 일부 EC2 환경에서 Docker Compose가 지원되지 않을 경우 Docker 명령어로 직접 실행할 수 있다.
