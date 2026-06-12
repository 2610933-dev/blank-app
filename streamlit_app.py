import streamlit as st

# 1. 데이터 정의 (기존 로직 그대로 유지)
room = [1, 2, 3, 4, 5]
housesize = [8, 18, 28, 38, 48]

# 웹 앱 제목 및 안내 등록
st.title("🏠 방 개수 맞춤형 평수 추천 시스템")
st.markdown("원하는 방의 개수를 입력하시면 알맞은 추천 평수를 안내해 드립니다.")
st.divider()  # 구분선

# 2. 입력값(Input): st.number_input 위젯 사용
# 기본값(value)은 1로 설정하며, 1~5 사이의 정수만 입력받도록 제한합니다.
choice = st.number_input(
    label="원하는 방의 개수를 입력하세요 (1 ~ 5):",
    min_value=1,
    max_value=5,
    value=1,
    step=1
)

# 3. 핵심 로직 처리 (기존 인덱스 접근 로직 유지)
selected_room = room[choice - 1]
selected_housesize = housesize[choice - 1]

# 4. 출력값(Output): st.success()와 st.write()를 활용해 깔끔하게 화면에 표시
st.subheader("📌 추천 결과")

# 강조된 성공 메시지 박스 출력
st.success(
    f"고객님이 원하시는 방의 개수 **{selected_room}개**에 추천하는 평수는 **{selected_housesize}평** 입니다."
)

# 추가 정보 시각화 (st.write와 데이터프레임 활용)
st.write("💡 **참고: 방 개수별 전체 추천 표**")
data = {"방 개수 (개)": room, "추천 평수 (평)": housesize}
st.dataframe(data, use_container_width=True)