import streamlit as st

st.title("🧪 나만의 금속 합금 시뮬레이터")

# 세션 상태 초기화
if "selected_metals" not in st.session_state:
    st.session_state.selected_metals = {}

# 사이드바 UI
st.sidebar.header("🛠️ 금속 및 비율 추가")
metal_options = ["철", "니켈", "크롬", "티타늄"]
selected_metal = st.sidebar.selectbox("금속을 선택하세요", metal_options)
percentage = st.sidebar.number_input("비율(%)을 입력하세요", min_value=1, max_value=100, value=10)

current_total = sum(st.session_state.selected_metals.values())

# 추가 버튼 (st.rerun을 제거하여 keyboard 오류 원인 차단)
if st.sidebar.button("합금에 추가하기"):
    if current_total + percentage > 100:
        st.sidebar.error(f"⚠️ 총비율이 100%를 초과할 수 없습니다! (남은 비율: {100 - current_total}%)")
    else:
        if selected_metal in st.session_state.selected_metals:
            st.session_state.selected_metals[selected_metal] += percentage
        else:
            st.session_state.selected_metals[selected_metal] = percentage

# 초기화 버튼
if st.sidebar.button("🔄 전체 초기화"):
    st.session_state.selected_metals = {}

# 메인 화면 표시
st.subheader("📊 현재 합금 배합 상태")
final_total = sum(st.session_state.selected_metals.values())

if not st.session_state.selected_metals:
    st.info("왼쪽 사이드바에서 금속을 추가해주세요.")
else:
    for metal, pct in st.session_state.selected_metals.items():
        st.write(f"🔹 **{metal}**: {pct}%")
    st.progress(final_total / 100)
    st.write(f"**현재 총 비율:** {final_total}% / 100%")

st.subheader("✨ 최종 결과")
if final_total == 100:
    st.success("🎉 성공! 완벽한 합금이 만들어졌습니다.")
    result_list = [f"{metal}({pct}%)" for metal, pct in st.session_state.selected_metals.items()]
    st.info(f"**🔬 완성된 합금 레시피:** {', '.join(result_list)}")
else:
    st.warning("❌ 아직 총합이 100%가 되지 않아 합금이 만들어지지 않았습니다.")