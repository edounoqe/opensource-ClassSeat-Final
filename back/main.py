from fastapi import FastAPI
from pydantic import BaseModel
from typing import List


app = FastAPI(title="ClassSeat API")


class SeatRequest(BaseModel):
    class_type: str
    sleepiness: str
    focus_level: str
    eye_contact_pressure: str
    with_friend: str


class SeatResponse(BaseModel):
    seat_name: str
    seat_zone: str
    recommendation_level: str
    reasons: List[str]
    tips: List[str]


@app.get("/")
def root():
    return {
        "message": "ClassSeat FastAPI server is running",
        "status": "ok"
    }


@app.post("/recommend", response_model=SeatResponse)
def recommend_seat(data: SeatRequest):
    score_front = 0
    score_middle = 0
    score_back = 0
    score_side = 0
    score_center = 0

    reasons = []
    tips = []

    # 1. 수업 유형 반영
    if data.class_type == "이론 강의":
        score_middle += 2
        score_side += 1
        reasons.append("이론 강의는 칠판과 화면이 잘 보이는 중간 구역이 적합합니다.")

    elif data.class_type == "실습 수업":
        score_front += 1
        score_middle += 2
        score_side += 1
        reasons.append("실습 수업은 설명을 놓치지 않으면서도 노트북 사용이 편한 중간 또는 사이드 자리가 좋습니다.")

    elif data.class_type == "발표 수업":
        score_front += 2
        score_side += 2
        reasons.append("발표 수업은 이동과 발표 준비가 쉬운 앞쪽 사이드 자리가 유리합니다.")

    elif data.class_type == "토론 수업":
        score_middle += 2
        score_center += 1
        reasons.append("토론 수업은 주변 사람들과 상호작용하기 쉬운 중간 구역이 적합합니다.")

    # 2. 졸림 정도 반영
    if data.sleepiness == "멀쩡함":
        score_middle += 1
        reasons.append("졸림이 적기 때문에 지나치게 앞자리에 앉지 않아도 집중을 유지할 수 있습니다.")

    elif data.sleepiness == "조금 졸림":
        score_front += 1
        score_middle += 1
        reasons.append("조금 졸린 상태라면 너무 뒤쪽보다는 앞쪽이나 중간 자리가 좋습니다.")

    elif data.sleepiness == "매우 졸림":
        score_front += 3
        score_back -= 2
        reasons.append("매우 졸린 상태에서는 뒷자리를 피하고 앞쪽에 앉는 것이 집중 유지에 도움이 됩니다.")
        tips.append("수업 전 물을 마시거나 가벼운 스트레칭을 하고 들어가는 것을 추천합니다.")

    # 3. 집중 필요도 반영
    if data.focus_level == "높음":
        score_front += 2
        score_middle += 2
        score_back -= 2
        reasons.append("집중 필요도가 높기 때문에 시야 방해가 적고 수업 몰입이 쉬운 앞쪽 또는 중간 자리가 적합합니다.")

    elif data.focus_level == "보통":
        score_middle += 2
        reasons.append("집중 필요도가 보통이라면 부담이 적은 중간 자리가 무난합니다.")

    elif data.focus_level == "낮음":
        score_back += 1
        score_side += 1
        reasons.append("집중 필요도가 낮다면 부담이 적은 뒤쪽이나 사이드 자리도 선택할 수 있습니다.")

    # 4. 교수님 시선 부담 반영
    if data.eye_contact_pressure == "부담 없음":
        score_center += 2
        score_front += 1
        reasons.append("교수님 시선 부담이 적기 때문에 중앙이나 앞쪽 자리도 괜찮습니다.")

    elif data.eye_contact_pressure == "조금 부담":
        score_side += 2
        score_middle += 1
        reasons.append("시선이 조금 부담된다면 정중앙보다 사이드 자리가 적합합니다.")

    elif data.eye_contact_pressure == "매우 부담":
        score_side += 3
        score_center -= 2
        score_front -= 1
        reasons.append("교수님 시선이 많이 부담된다면 정중앙과 맨 앞자리는 피하는 것이 좋습니다.")

    # 5. 친구 동반 여부 반영
    if data.with_friend == "혼자":
        score_side += 1
        reasons.append("혼자 듣는 수업이라면 출입과 집중이 편한 사이드 자리가 좋습니다.")

    elif data.with_friend == "친구와 함께":
        score_middle += 1
        score_back += 1
        reasons.append("친구와 함께 앉는 경우 대화가 너무 많아지지 않도록 중간 구역을 추천합니다.")
        tips.append("친구와 앉더라도 수업 중 대화가 많아질 것 같다면 한 칸 정도 떨어져 앉는 것도 좋습니다.")

    # 최종 앞/중간/뒤 결정
    row_scores = {
        "앞쪽": score_front,
        "중간": score_middle,
        "뒤쪽": score_back
    }

    position_scores = {
        "사이드": score_side,
        "중앙": score_center
    }

    best_row = max(row_scores, key=row_scores.get)
    best_position = max(position_scores, key=position_scores.get)

    seat_name = f"{best_row} {best_position} 자리"

    # 추천 강도
    total_score = row_scores[best_row] + position_scores[best_position]

    if total_score >= 7:
        recommendation_level = "강력 추천"
    elif total_score >= 4:
        recommendation_level = "추천"
    else:
        recommendation_level = "무난한 선택"

    seat_zone = f"{best_row} 구역 / {best_position}"

    # 상황별 추가 팁
    if best_row == "앞쪽":
        tips.append("앞쪽 자리는 졸림 방지와 집중에는 좋지만, 시선 부담이 있을 수 있습니다.")

    if best_row == "중간":
        tips.append("중간 자리는 화면 가독성과 부담감의 균형이 좋아 대부분의 수업에 무난합니다.")

    if best_row == "뒤쪽":
        tips.append("뒤쪽 자리는 부담은 적지만 졸리거나 집중이 흐트러질 가능성이 있습니다.")

    if best_position == "사이드":
        tips.append("사이드 자리는 교수님 시선 부담이 적고 출입이 비교적 편합니다.")

    if best_position == "중앙":
        tips.append("중앙 자리는 화면과 칠판을 보기 좋지만 시선이 부담될 수 있습니다.")

    return SeatResponse(
        seat_name=seat_name,
        seat_zone=seat_zone,
        recommendation_level=recommendation_level,
        reasons=reasons,
        tips=tips
    )