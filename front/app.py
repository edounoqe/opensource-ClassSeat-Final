import streamlit as st
import requests


API_URL = "http://backend:8000/recommend"


st.set_page_config(
    page_title="ClassSeat",
    page_icon="🪑",
    layout="centered"
)


st.title("🪑 ClassSeat")
st.subheader("수업 상황별 강의실 자리 추천 서비스")

st.write(
    "수업 유형, 졸림 정도, 집중 필요도 등을 입력하면 "
    "오늘 앉기 좋은 강의실 자리를 추천해드립니다."
)

st.divider()

with st.container():
    st.markdown("### 1. 오늘 수업 정보를 입력하세요")

    class_type = st.selectbox(
        "수업 유형",
        ["이론 강의", "실습 수업", "발표 수업", "토론 수업"]
    )

    sleepiness = st.radio(
        "오늘 졸림 정도",
        ["멀쩡함", "조금 졸림", "매우 졸림"],
        horizontal=True
    )

    focus_level = st.selectbox(
        "집중 필요도",
        ["높음", "보통", "낮음"]
    )

    eye_contact_pressure = st.selectbox(
        "교수님 시선 부담",
        ["부담 없음", "조금 부담", "매우 부담"]
    )

    with_friend = st.radio(
        "친구와 같이 앉나요?",
        ["혼자", "친구와 함께"],
        horizontal=True
    )

st.divider()

if st.button("내 자리 추천받기", use_container_width=True):
    payload = {
        "class_type": class_type,
        "sleepiness": sleepiness,
        "focus_level": focus_level,
        "eye_contact_pressure": eye_contact_pressure,
        "with_friend": with_friend
    }

    try:
        response = requests.post(API_URL, json=payload, timeout=5)

        if response.status_code == 200:
            result = response.json()

            st.success("추천 결과가 도착했습니다!")

            st.markdown("## 추천 자리")
            st.markdown(f"### {result['seat_name']}")

            st.write(f"**추천 구역:** {result['seat_zone']}")
            st.write(f"**추천 강도:** {result['recommendation_level']}")

            st.markdown("### 추천 이유")
            for reason in result["reasons"]:
                st.write(f"- {reason}")

            st.markdown("### 자리 선택 팁")
            for tip in result["tips"]:
                st.info(tip)

            st.divider()

            st.caption(
                "이 결과는 사용자가 입력한 수업 상황을 기반으로 FastAPI 서버에서 생성된 추천 결과입니다."
            )

        else:
            st.error("추천 결과를 불러오지 못했습니다.")
            st.write(f"상태 코드: {response.status_code}")

    except requests.exceptions.RequestException:
        st.error("FastAPI 서버와 연결할 수 없습니다.")
        st.write("Docker Compose에서 backend 컨테이너가 실행 중인지 확인하세요.")