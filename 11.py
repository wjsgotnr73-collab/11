import random

def ai_recycle_counselor():
    print("\n" + "🤖" * 25)
    print(" [AI 분리배출 전략 분석기 v1.0] ")
    print("🤖" * 25)

    # (시나리오) 기상청 API에서 받아온 실시간 데이터라고 가정
    weather_status = {
        "rain": 80,      # 강수 확률 80%
        "wind": 12,      # 풍속 12m/s (강함)
        "humidity": 90   # 습도 90%
    }

    item = input("\n🗑️ 버리려는 물건을 입력하세요: ").strip()

    # AI 조언 뭉치 (상황별로 풍부하게 준비)
    bad_weather_comments = [
        "지금 나가면 박스가 걸레짝이 될 거예요. AI 분석 결과, 내일 아침 배출을 강력 권고합니다.",
        "습도가 너무 높아요. 종이류는 습기를 먹으면 재활용 등급이 떨어집니다. 참으시죠.",
        "풍속이 장난 아니네요. 스티로폼 내놓았다간 이웃집 창문을 때릴지도 모릅니다."
    ]
    
    good_weather_comments = [
        "기상 조건 완벽합니다. 지금 바로 버리고 오세요! 운동도 되고 좋잖아요?",
        "분리배출하기 딱 좋은 날씨네요. 깨끗하게 비워서 내놓는 센스 잊지 마세요."
    ]

    print(f"\n🔍 '{item}' 배출 환경 분석 중...")
    
    # AI의 판단 로직 (단순 노출이 아니라 수치로 판단하는 척!)
    risk_score = (weather_status['rain'] * 0.6) + (weather_status['wind'] * 0.4)

    if risk_score > 50:
        status = "🔴 배출 위험 (매우 권장하지 않음)"
        advice = random.choice(bad_weather_comments)
    else:
        status = "🟢 배출 적합 (지금이 기회!)"
        advice = random.choice(good_weather_comments)

    print(f"📊 분석 결과: {status}")
    print(f"💡 AI 조언: {advice}")

if __name__ == "__main__":
    ai_recycle_counselor()